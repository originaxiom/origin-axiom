// Todd-Coxeter for the Fibonacci groups F(2,k) = < x_0 .. x_{k-1} | x_i x_{i+1} = x_{i+2} >, on x_0, x_1 (the rest eliminated), over the trivial subgroup. Prints the order when the table closes. usage: tc k max
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <string>
#include <algorithm>
using namespace std;
typedef vector<int> W;                                   // letters 0 a, 1 A, 2 b, 3 B
static inline int iv(int g) { return g ^ 1; }
W inv(const W &w) { W r; for (int i = (int)w.size() - 1; i >= 0; --i) r.push_back(iv(w[i])); return r; }
W mul(const W &a, const W &b) { W r = a; for (int g : b) { if (!r.empty() && r.back() == iv(g)) r.pop_back(); else r.push_back(g); } return r; }
int N = 0, MAXN; vector<int> t[4], par; long alive = 0; vector<pair<int,int>> q;
int rep(int c) { while (par[c] != c) { par[c] = par[par[c]]; c = par[c]; } return c; }
int fresh() { if (N >= MAXN) return -1; for (int g = 0; g < 4; ++g) t[g].push_back(-1); par.push_back(N); ++alive; return N++; }
void merge(int a, int b) { a = rep(a); b = rep(b); if (a == b) return; if (a > b) swap(a, b); par[b] = a; --alive; q.push_back({a, b}); }
void coincide(int a, int b) {
  size_t h = q.size(); merge(a, b);
  for (; h < q.size(); ++h) { int d = q[h].second;
    for (int g = 0; g < 4; ++g) { int e = t[g][d]; if (e < 0) continue; t[g][d] = -1; if (t[iv(g)][e] == d) t[iv(g)][e] = -1; int u = rep(d), v = rep(e);
      if (t[g][u] >= 0) merge(v, t[g][u]); else if (t[iv(g)][v] >= 0) merge(u, t[iv(g)][v]); else { t[g][u] = v; t[iv(g)][v] = u; } } }
  q.clear();
}
bool scan(int c, const W &w, bool fill) {
  while (true) { int f = c, i = 0, b = c, j = (int)w.size() - 1;
    while (i <= j && t[w[i]][f] >= 0) f = t[w[i++]][f];
    if (i > j) { if (f != c) coincide(f, c); return true; }
    while (j >= i && t[iv(w[j])][b] >= 0) b = t[iv(w[j--])][b];
    if (j < i) { coincide(f, b); return true; }
    if (j == i) { t[w[i]][f] = b; t[iv(w[i])][b] = f; return true; }
    if (!fill) return true; int n = fresh(); if (n < 0) return false; t[w[i]][f] = n; t[iv(w[i])][n] = f; }
}
int main(int c, char **v) {
  int k = atoi(v[1]); MAXN = atoi(v[2]); vector<W> x(k + 2); x[0] = {0}; x[1] = {2}; for (int i = 2; i < k + 2; ++i) x[i] = mul(x[i - 2], x[i - 1]);
  vector<W> R; if (k >= 1) { for (int s = 0; s < 2; ++s) { W r = mul(x[k + s], inv(x[s])); while (r.size() > 1 && r.front() == iv(r.back())) r = W(r.begin() + 1, r.end() - 1); if (!r.empty()) R.push_back(r); } }
  // the same relators read from each x_i (all are consequences; they help the table to close)
  for (int i = 1; i + 2 <= k; ++i) { /* x_i x_{i+1} = x_{i+2} with indices mod k, words in a, b taken from the shorter side */ W a = x[i % k], b = x[(i + 1) % k], d = x[(i + 2) % k]; W r = mul(mul(a, b), inv(d)); if (!r.empty()) R.push_back(r); }
  fresh(); bool ok = true; long done = 0;
  for (int c0 = 0; c0 < N && ok; ++c0) { if (par[c0] != c0) continue; for (auto &r : R) { if (par[c0] != c0) break; ok = scan(c0, r, true); if (!ok) break; } if (par[c0] == c0 && ok) for (int g = 0; g < 4; ++g) if (t[g][c0] < 0) { int n = fresh(); if (n < 0) { ok = false; break; } t[g][c0] = n; t[iv(g)][n] = c0; } ++done;
    if ((done & 0xfff) == 0) for (int d = 0; d < N; ++d) if (par[d] == d) for (auto &r : R) { if (par[d] != d) break; scan(d, r, false); } }
  if (ok) printf("F(2,%d): order %ld (%d rows used)\n", k, alive, N); else printf("F(2,%d): not closed within %d rows, %ld alive\n", k, MAXN, alive); return 0;
}
