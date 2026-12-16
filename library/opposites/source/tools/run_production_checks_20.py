#!/usr/bin/env python3
"""Run the supplied production scanners without changing their measurements.

Exit status reports execution success only. Scanner candidates require review;
the resulting JSON deliberately does not equate exit code zero with page quality.
"""
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import argparse
import json
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--pdf', type=Path, default=ROOT / 'pdf/AMTO_Revision_20_Complete.pdf')
    parser.add_argument('--master', type=Path, default=ROOT / 'source/A_Mathematical_Theory_of_Opposites_Master_20.txt')
    parser.add_argument('--output', type=Path, default=ROOT / 'reports/production_checks_20')
    parser.add_argument('--skip-figures', action='store_true')
    parser.add_argument('--jobs', type=int, default=3)
    args = parser.parse_args()
    pdf, master, out = args.pdf.resolve(), args.master.resolve(), args.output.resolve()
    assert pdf.is_file() and master.is_file()
    out.mkdir(parents=True, exist_ok=True)
    specs = [
        ('folioclash', [str(pdf)]),
        ('widows', [str(pdf)]),
        ('leadins', [str(pdf)]),
        ('monofont', [str(pdf)]),
        ('splittables', [str(pdf), str(master), str(out / 'splittables.tsv')]),
        ('contlines', [str(master)]),
        ('xrefnames', [str(ROOT / 'figures/groups_print')]),
    ]
    if not args.skip_figures:
        specs += [
            ('inkhits', [str(pdf), str(out / 'inkhits300_level20.tsv'), '300', '20']),
            ('hiddenlines', [str(pdf), str(out / 'hiddenlines.tsv')]),
            ('textclash', [str(pdf), str(out / 'textclash.tsv')]),
        ]

    def run(spec):
        name, arguments = spec
        command = [sys.executable, '-I', str(ROOT / 'tools' / (name + '.py')), *arguments]
        start = time.monotonic()
        process = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
        text = process.stdout + process.stderr
        (out / (name + '.console.log')).write_text(text)
        result = {'name': name, 'command': command, 'exit_code': process.returncode,
                  'seconds': round(time.monotonic() - start, 2),
                  'result_lines': text.splitlines(),
                  'measurement_requires_review': True}
        print(name + ': ' + (text.splitlines()[0] if text.splitlines() else '(no matches reported)') +
              f' [exit {process.returncode}]', flush=True)
        return result

    results = []
    with ThreadPoolExecutor(max_workers=max(1, min(args.jobs, 4))) as executor:
        futures = [executor.submit(run, spec) for spec in specs]
        for future in as_completed(futures):
            results.append(future.result())
    results.sort(key=lambda r: r['name'])
    report = {'revision': 20, 'pdf': str(pdf), 'master': str(master),
              'all_commands_completed': all(r['exit_code'] == 0 for r in results),
              'layout_acceptance': 'Review raw findings and rendered pages; execution success is not a quality verdict.',
              'checks': results}
    (out / 'SCANNER_RESULTS_20.json').write_text(json.dumps(report, indent=2) + '\n')
    raise SystemExit(0 if report['all_commands_completed'] else 1)


if __name__ == '__main__':
    main()
