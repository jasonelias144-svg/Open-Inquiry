#!/usr/bin/env python3
"""Extract verified final plates and run the four supplied review scanners."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse
import csv
import hashlib
import json
import re
import shutil
import subprocess
import sys
import time

import fitz


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--package', type=Path, required=True)
    parser.add_argument('--complete', type=Path, required=True)
    parser.add_argument('--audit', type=Path, required=True)
    args = parser.parse_args()
    root = args.package.resolve()
    output = root / 'reports/figure_review_20'
    output.mkdir(parents=True, exist_ok=True)
    audit = json.loads(args.audit.read_text(encoding='utf-8'))
    assert audit['pass'] and audit['master_page_locator_check_required']
    assert not audit['master_page_locator_differences']
    assert audit['complete_pdf_sha256'] == sha(args.complete)
    pages = {int(number): page for number, page in audit['complete_plate_pages'].items()}
    assert set(pages) == set(range(1, 117))
    proof_path = output / 'All_116_Plates_20.pdf'
    with fitz.open(args.complete) as complete:
        with fitz.open() as proof:
            for number in range(1, 117):
                page = pages[number] - 1
                proof.insert_pdf(complete, from_page=page, to_page=page)
            proof.set_metadata({'title': 'Revision 20: all 116 plates extracted from the final complete edition',
                                'subject': 'Figure review proof; page n contains Figure n',
                                'creator': 'Final figure review'})
            proof.save(proof_path, garbage=4, deflate=True)
    with fitz.open(proof_path) as proof:
        assert len(proof) == 116
        for number, page in enumerate(proof, 1):
            match = re.search(r'FIGURE\s+(\d+)\s*/\s*(?:CHAPTER|APPENDIX)', page.get_text())
            assert match and int(match[1]) == number
    if args.audit.resolve() != (output / 'FINAL_FIGURE_INTEGRITY_20.json').resolve():
        shutil.copy2(args.audit, output / 'FINAL_FIGURE_INTEGRITY_20.json')
    jobs = {
        'inkhits': [sys.executable, '-I', str(root / 'tools/inkhits.py'), str(proof_path),
                    str(output / 'inkhits300_level20.tsv'), '300', '20'],
        'hiddenlines': [sys.executable, '-I', str(root / 'tools/hiddenlines.py'), str(proof_path),
                        str(output / 'hiddenlines.tsv')],
        'textclash': [sys.executable, '-I', str(root / 'tools/textclash.py'), str(proof_path),
                      str(output / 'textclash.tsv')],
        'xrefnames': [sys.executable, '-I', str(root / 'tools/xrefnames.py'),
                      str(root / 'figures/groups_print')],
    }
    def run(item):
        name, command = item
        start = time.monotonic()
        result = subprocess.run(command, cwd=root, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        (output / (name + '.console.log')).write_text(result.stdout, encoding='utf-8')
        assert result.returncode == 0, (name, result.stdout[-3000:])
        print(name, result.stdout.strip(), flush=True)
        return {'name': name, 'command': command, 'exit_code': result.returncode,
                'seconds': round(time.monotonic() - start, 3), 'stdout': result.stdout.strip(),
                'script_sha256': sha(root / 'tools' / (name + '.py'))}
    with ThreadPoolExecutor(max_workers=3) as pool:
        results = list(pool.map(run, jobs.items()))
    counts = {}
    for name, filename in [('inkhits', 'inkhits300_level20.tsv'), ('hiddenlines', 'hiddenlines.tsv'),
                           ('textclash', 'textclash.tsv')]:
        with (output / filename).open(newline='', encoding='utf-8') as handle:
            rows = list(csv.DictReader(handle, delimiter='\t'))
        counts[name] = {'candidate_rows': len(rows), 'figures': sorted({int(row['figure']) for row in rows})}
    report = {'source_complete_pdf': str(args.complete), 'source_complete_pdf_sha256': sha(args.complete),
              'master_sha256': audit['master_sha256'], 'proof_pdf': str(proof_path),
              'proof_pdf_sha256': sha(proof_path), 'proof_pages': 116,
              'proof_page_to_complete_physical_page': pages,
              'scanners': results, 'raw_candidate_counts': counts,
              'review_status': 'Scans complete; candidates require visual adjudication.'}
    (output / 'SCANNER_RUN_20.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(counts, indent=2), flush=True)


if __name__ == '__main__':
    main()
