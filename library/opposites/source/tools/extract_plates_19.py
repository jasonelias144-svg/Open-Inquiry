#!/usr/bin/env python3
"""Extract all 116 plates at their actual printed book scale, in reader order.

This is a reproducible input for the supplied historical platesections.py
diagnostic. That diagnostic does not measure the actual new section anchors.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re
import fitz


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('book', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    pattern = re.compile(r'FIGURE\s+(\d+)\s*[/•-]\s*(?:CHAPTER\s+\d+|APPENDIX\s+[A-M])', re.I)
    with fitz.open(args.book) as source:
        pages = {}
        for index, page in enumerate(source):
            for match in pattern.finditer(page.get_text()):
                number = int(match.group(1))
                if number in pages:
                    raise ValueError(f'Duplicate figure {number}')
                pages[number] = index
        if set(pages) != set(range(1, 117)):
            raise ValueError('The book does not contain exactly figures 1 through 116')
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with fitz.open() as extracted:
            for number in range(1, 117):
                index = pages[number]
                extracted.insert_pdf(source, from_page=index, to_page=index)
            extracted.save(args.output, garbage=4, deflate=True)
    report = {
        'book': str(args.book),
        'book_sha256': hashlib.sha256(args.book.read_bytes()).hexdigest(),
        'extracted_plates': 116,
        'physical_pages': {str(n): pages[n] + 1 for n in range(1, 117)},
        'scale': 'Unchanged from the complete book PDF; no resizing or rerendering',
    }
    args.output.with_suffix('.json').write_text(json.dumps(report, indent=2) + '\n')
    print('Extracted all 116 plates at the actual printed scale, in reader order')


if __name__ == '__main__':
    main()
