#!/usr/bin/env python3
"""Overlap-aware audit of a master's recognized URLs in a rendered PDF.

Usage: audit_url_occurrences.py MASTER PDF OUTPUT_JSON
Read-only for the inputs; writes only OUTPUT_JSON. Mirrors the supplied
urlocc.py's page-start and 400-character continuation convention while using
one longest-first alternation to prevent prefix URLs from matching twice.
"""
import collections
import hashlib
import json
from pathlib import Path
import re
import sys

import fitz


def audit(master_path, pdf_path):
    source = Path(master_path)
    pdf = Path(pdf_path)
    source_bytes = source.read_bytes()
    pdf_bytes = pdf.read_bytes()
    raw = [
        u.rstrip('.,;)')
        for u in re.findall(r'https?://[^\s)<>\]]+', source_bytes.decode('utf-8'))
    ]
    urls = sorted(set(raw), key=lambda u: (-len(u), u))
    pattern = re.compile('|'.join(re.escape(u) for u in urls))
    with fitz.open(pdf) as doc:
        pages = [p.get_text() for p in doc]
    whole = []
    whitespace_removed = []
    supplied_style_count = 0
    for i, text in enumerate(pages):
        continuation = pages[i + 1][:400] if i + 1 < len(pages) else ''
        joined = (text + continuation).replace('\n', '')
        stripped = re.sub(r'\s+', '', text + continuation)
        joined_length = len(text.replace('\n', ''))
        stripped_length = len(re.sub(r'\s+', '', text))
        for target, normalized, current_length in (
            (whole, joined, joined_length),
            (whitespace_removed, stripped, stripped_length),
        ):
            target.extend(
                {'page': i + 1, 'url': m.group(0), 'start': m.start(), 'end': m.end()}
                for m in pattern.finditer(normalized)
                if m.start() < current_length
            )
        supplied_style_count += sum(
            1 for url in urls for m in re.finditer(re.escape(url), joined)
            if m.start() < joined_length
        )
    source_counts = collections.Counter(raw)
    whole_counts = collections.Counter(m['url'] for m in whole)
    stripped_counts = collections.Counter(m['url'] for m in whitespace_removed)
    differences = [
        {'url': u, 'source': source_counts[u], 'pdf_whole': whole_counts[u],
         'pdf_whitespace_removed': stripped_counts[u]}
        for u in urls
        if not source_counts[u] == whole_counts[u] == stripped_counts[u]
    ]
    prefix_pairs = [
        {'short': a, 'long': b, 'long_source_occurrences': source_counts[b]}
        for a in urls for b in urls if a != b and a in b
    ]
    license_url = 'https://creativecommons.org/publicdomain/zero/1.0/'
    license_pages = [m['page'] for m in whole if m['url'] == license_url]
    return {
        'method': 'Longest-known-URL-first, nonoverlapping regex; same current-page start and next-400-character convention as supplied urlocc.py.',
        'master_path': str(source),
        'master_sha256': hashlib.sha256(source_bytes).hexdigest(),
        'pdf_path': str(pdf),
        'pdf_sha256': hashlib.sha256(pdf_bytes).hexdigest(),
        'pdf_pages': len(pages),
        'source_occurrences': len(raw),
        'source_distinct': len(urls),
        'pdf_whole_nonoverlapping_occurrences': len(whole),
        'pdf_whitespace_removed_nonoverlapping_occurrences': len(whitespace_removed),
        'pdf_distinct_whole_nonoverlapping': len(whole_counts),
        'supplied_style_overlapping_occurrence_count': supplied_style_count,
        'overlapping_count_excess': supplied_style_count - len(whole),
        'known_substring_pairs': prefix_pairs,
        'per_url_count_differences': differences,
        'cc0_license_pdf_pages': license_pages,
        'matching_occurrences': whole,
    }


if __name__ == '__main__':
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    result = audit(sys.argv[1], sys.argv[2])
    Path(sys.argv[3]).write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8'
    )
    print(json.dumps({k: v for k, v in result.items() if k != 'matching_occurrences'},
                     ensure_ascii=False, indent=2))
