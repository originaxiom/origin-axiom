"""Frame C pinned (main's M73, K10): the files of main that frame C is built from, each by its git blob hash at main's
commit MAIN_COMMIT. Frame C is parts(Re tau, Im tau, a, b, sector)[2]["S"] of determinant_law.py, with U_of of
cusp_mixing.py; parts builds the coupling with B1940's frame_mp.py and the modules and tables it reads, all listed here.
check(root) returns the paths whose bytes differ from the pin (empty when every file is main's at MAIN_COMMIT)."""
import hashlib, pathlib
MAIN_COMMIT = "223abc58daefbcb38e45e6f46045d8d098b916a4"
PINS = [
    ("frontier/B1945_the_frames_cusp_exponents/verification/determinant_law.py",
     "c342b9a859679526f044f0efe295867205ec3032"),
    ("frontier/B1945_the_frames_cusp_exponents/verification/cusp_mixing.py",
     "d5df9810f66b40cd4cb4ba8d7b1f235a1cae1425"),
    ("frontier/B1940_the_area_options_corrected_in_extended_precision/verification/frame_mp.py",
     "7a2546ee13b0ab010ab72cd096963227476f9d5c"),
    ("frontier/B1932_the_big_runs_values_committed_frame_c_with_the_exact_weight_in_four_declared_options/verification/fiber_grid_t90.py",
     "d92eb87b8559f55c32c401a6ab0dc8ee96d45992"),
    ("frontier/B1928_the_read_out_on_the_whole_is_one_average_over_the_24_points_of_order_5/verification/fiber_grid.py",
     "79cc3224df365effa8e9f34b54b3b8cef52957df"),
    ("frontier/B1927_the_canonical_end_is_covariant_the_read_out_needs_no_chosen_end_and_analyticity_picks_the_length_two_horocycle/verification/canon_readout.py",
     "9d7e0b073a361605558584b9931b7866bd601408"),
    ("frontier/B1927_the_canonical_end_is_covariant_the_read_out_needs_no_chosen_end_and_analyticity_picks_the_length_two_horocycle/verification/grid.json",
     "c7c61a7c18e72c7ac265ec17065e08f2f4b1bf1a"),
    ("frontier/B1924_the_read_out_on_the_whole_first_runs_threads_converge_and_the_twin_fades/verification/whole_average.py",
     "e66347d1893065aeb30e5a4ab9fb3a17ad78e3fa"),
    ("frontier/B1924_the_read_out_on_the_whole_first_runs_threads_converge_and_the_twin_fades/verification/thread_average.py",
     "34be14f3a1555a82ee2018fdf5955603339e7c2b"),
    ("frontier/B1924_the_read_out_on_the_whole_first_runs_threads_converge_and_the_twin_fades/verification/fast_norm.py",
     "0ca24a8881ab5935620e929b6698196ae6bb704d"),
    ("frontier/B1724_the_readings_covariance/verification/covariance.py",
     "70fa79aa2d58409f2fc353e2e49e12a7587b8ce0"),
    ("frontier/B1716_the_zeros_derived/verification/b1656_funcs.py",
     "34366e8f1d725ebecbbcc2e128f55b5f29780db1"),
    ("frontier/B1691_the_exponents_at_the_two_fixed_points/verification/qseries.py",
     "9f8100f971aa53f4a36bcc674ce86e1fe706bf84"),
    ("frontier/B1667_the_canonical_cusp/verification/the_canonical_cusp.json",
     "48620e9618432ee20afb41bbdd898268831225bc"),
]
def blob(path):
    data = pathlib.Path(path).read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
def check(root):
    root = pathlib.Path(root)
    return [p for p, h in PINS if not (root / p).is_file() or blob(root / p) != h]
