import json, numpy as np
from scipy.interpolate import RectBivariateSpline
G = json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'r_grid.json')))
xs, ys = np.array(G["xs"]), np.array(G["ys"])


class R:
    def __init__(self, sector):
        self.sp = []
        self.k = []
        for i in range(2):
            Z = np.array([[np.log(G["r"]["%s,%s" % (x, y)][sector][i]) for y in G["ys"]] for x in G["xs"]])
            self.sp.append(RectBivariateSpline(xs, ys, Z, kx=3, ky=3))
            k = -(Z[:, -1] - Z[:, -2]) / (ys[-1] - ys[-2])        # d ln r / dy at the top, per x
            self.k.append(np.mean(k))
        self.top = ys[-1]

    def ln(self, x, y):
        x = np.clip(x, 0, 0.5)
        out = []
        for i in range(2):
            yc = np.minimum(y, self.top)
            v = self.sp[i].ev(x, np.maximum(yc, ys[0]))
            v = v - self.k[i] * np.maximum(y - self.top, 0)
            out.append(v)
        return np.array(out)
