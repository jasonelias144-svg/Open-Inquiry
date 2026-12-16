import sys, pathlib, traceback; sys.path.insert(0, str(pathlib.Path(__file__).parent))
import test_split, test_base_url
fails = 0
for t in (test_split, test_base_url):
  for n in dir(t):
    if n.startswith("test_"):
        try: getattr(t, n)(); print("ok  ", n)
        except Exception: fails += 1; print("FAIL", n); traceback.print_exc()
sys.exit(fails)
