"""Test build of the complete edition from Master 19 on this machine (TeX Live 2023), using the
Revision 18 pipeline with only two changes: patches/PIPELINE_19.diff applied, and the master file
(source/..._Master_18.txt holding Master 19, with MASTER_SHA in run_revision18_build.py set to its
SHA-256). Proves the master compiles and exports; it is not the Revision 19 build (none of the
pipeline or figure items, no atlas page recomputation). Run from the copied package root."""
import sys, os, importlib.util
sys.path.insert(0, os.getcwd())
spec = importlib.util.spec_from_file_location('rb', 'run_revision18_build.py'); rb = importlib.util.module_from_spec(spec); spec.loader.exec_module(rb)
rb.initialize()
rb.regenerate('r19test')
print(rb.build_pdf('Complete_Master', 'r19test', clean=True))
