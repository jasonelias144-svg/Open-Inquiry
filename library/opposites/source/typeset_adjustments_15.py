#!/usr/bin/env python3
"""Mechanical TeX layout changes; source master is never edited."""
from pathlib import Path
import sys
for name in sys.argv[1:]:
 p=Path(name);s=p.read_text()
 old=r"Measure.position";new=r"Measure.\newline position"
 n=s.count(old)
 if n!=2 and p.name in ("Complete_Master.tex","Volume_II.tex"):
  raise AssertionError((p,n))
 s=s.replace(old,new)
 p.write_text(s)
 print(p.name,"measure headings divided:",n)
