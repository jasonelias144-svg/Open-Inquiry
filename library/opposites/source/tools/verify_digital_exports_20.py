#!/usr/bin/env python3
"""Independent source, text, formula, metadata and navigation audit for exports."""
from pathlib import Path, PurePosixPath
import argparse
import collections
import hashlib
import json
import os
import posixpath
import re
import subprocess
import unicodedata
import urllib.parse
import zipfile
import base64
from lxml import etree, html

ROOT = Path(__file__).resolve().parents[1]
STEM = 'A_Mathematical_Theory_of_Opposites_20'
READER = 'markdown+raw_tex+tex_math_single_backslash+autolink_bare_uris'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def tokens(text):
    return re.findall(r'[^\W_]+(?:[’\'][^\W_]+)*', unicodedata.normalize('NFKC', text))


def projection(document):
    """Visible prose/code tokens with each formula represented in sequence."""
    parts, formulas, raw_tex = [], [], []
    def visit(node):
        if isinstance(node, dict):
            kind, value = node.get('t'), node.get('c')
            if kind == 'Str':
                parts.append(value)
            elif kind in ('Code', 'CodeBlock'):
                parts.append(value[1])
            elif kind == 'Math':
                formulas.append(value[1])
                parts.append('AMTOMATH' + str(len(formulas)))
            elif kind in ('RawInline', 'RawBlock'):
                if value[0] in ('tex', 'latex'):
                    match=re.fullmatch(r'\\textrm\{([^{}]+)\}',value[1])
                    if match: parts.append(match[1])
                    else: raw_tex.append(value[1])
            elif value is not None:
                visit(value)
        elif isinstance(node, list):
            for value in node:
                visit(value)
    visit(document['blocks'])
    return tokens(' '.join(parts)), formulas, raw_tex


def parse_markdown(text):
    result = subprocess.run(['pandoc', '-f', READER, '-t', 'json'], input=text,
                            text=True, capture_output=True, check=True)
    if result.stderr.strip():
        raise ValueError('Pandoc parsing warning: ' + result.stderr)
    return json.loads(result.stdout)


def check(condition, message):
    if not condition:
        raise ValueError(message)


def equal_sequence(expected, actual, label):
    if expected != actual:
        i = next((i for i, pair in enumerate(zip(expected, actual)) if pair[0] != pair[1]),
                 min(len(expected), len(actual)))
        raise ValueError(f'{label}: lengths {len(expected)}/{len(actual)}, first difference {i}: ' +
                         repr(expected[max(0, i-8):i+8]) + ' != ' +
                         repr(actual[max(0, i-8):i+8]))


def visible_projection(documents):
    parts, formulas = [], []
    for document in documents:
        body = document.xpath('//*[local-name()="body"]')[0]
        for node in body.xpath('.//*[local-name()="nav" or @id="title-block-header"]'):
            node.getparent().remove(node)
        for node in body.xpath('.//*[local-name()="section" and @id="a-mathematical-theory-of-opposites"]/*[local-name()="h1" and @class="unnumbered"]'):
            check(' '.join(node.itertext())=='A Mathematical Theory of Opposites',
                  'Unexpected automatically generated EPUB front heading')
            node.getparent().remove(node)
        for node in body.xpath('.//*[contains(concat(" ",normalize-space(@class)," ")," digital-extra ")]'):
            node.getparent().remove(node)
        fallback = body.xpath('.//*[local-name()="span" and contains(concat(" ",normalize-space(@class)," ")," math ")]')
        check(not fallback, 'Unconverted formula fallback in digital output')
        for node in body.xpath('.//*[local-name()="math"]'):
            annotation = node.xpath('.//*[local-name()="annotation" and @encoding="application/x-tex"]')
            check(len(annotation) == 1, 'Formula lacks one retained TeX annotation')
            formulas.append(annotation[0].text or '')
            tail = node.tail or ''
            node.clear()
            node.text = ' AMTOMATH' + str(len(formulas)) + ' '
            node.tail = tail
        parts.extend(body.itertext())
    return tokens(' '.join(parts)), formulas


def ids(document):
    values = document.xpath('//@id')
    check(len(values) == len(set(values)), 'Duplicate XML/HTML identifiers')
    return set(values)


def illustration_id(asset):
    if asset['kind']=='numbered_plate': return 'plate-'+str(asset['number'])
    if asset['kind']=='inline_diagram': return 'inline-diagram-'+asset['section'].replace('.','-')
    return 'construction-plate'


def check_illustrations(documents, assets, resource):
    expected={illustration_id(a):a for a in assets}
    found={}
    for name,document in documents.items():
        for node in document.xpath('//*[local-name()="img"]'):
            identifier=node.get('id')
            check(identifier in expected,'Unexpected digital image: '+str(identifier))
            check(identifier not in found,'Duplicate digital image: '+str(identifier))
            asset=expected[identifier]
            check(node.get('alt')==asset['alt'],'Image alt text differs: '+identifier)
            data=resource(name,node.get('src'))
            check(digest(data)==asset['svg_sha256'],'Image bytes differ from vector source conversion: '+identifier)
            svg=etree.fromstring(data,etree.XMLParser(resolve_entities=False,no_network=True))
            check(etree.QName(svg).localname=='svg','Image is not SVG: '+identifier)
            check(bool(svg.xpath('//*[local-name()="path"]')),'Vector asset contains no paths: '+identifier)
            check(not svg.xpath('//*[local-name()="image"]'),'Raster element found in SVG: '+identifier)
            if asset['kind']=='numbered_plate':
                containers=node.xpath('ancestor::*[local-name()="section"]')
                check(any(c.get('id')=='figure-'+str(asset['number']) for c in containers),
                      'Plate is not under its numbered figure heading: '+identifier)
            found[identifier]=digest(data)
    check(set(found)==set(expected),'Missing illustrated assets: '+repr(sorted(set(expected)-set(found))))
    return len(found)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--master', type=Path, required=True)
    parser.add_argument('--reading-input', type=Path, required=True)
    parser.add_argument('--output-dir', type=Path, required=True)
    parser.add_argument('--report-dir', type=Path, required=True)
    args = parser.parse_args()
    args.report_dir.mkdir(parents=True, exist_ok=True)
    master_bytes = args.master.read_bytes()
    master_sha = digest(master_bytes)
    machine_bytes = (ROOT / 'text' / (STEM + '.md')).read_bytes()
    machine = machine_bytes.decode('utf-8')
    recovered = re.sub(r'\ASPDX-License-Identifier: CC0-1.0\n<!-- MACHINE_NOTE_BEGIN -->.*?<!-- MACHINE_NOTE_END -->\n\n',
                       '', machine, count=1, flags=re.S)
    recovered = re.sub(r'<!-- FIGURE_INSERT_BEGIN \d+ -->\n.*?<!-- FIGURE_INSERT_END \d+ -->\n',
                       '', recovered, flags=re.S)
    check(recovered.encode('utf-8') == master_bytes, 'Reversible Markdown does not recover selected master bytes')
    check('Version 20, 2026-11-20.' in machine, 'Wrong digital version/date')
    check('`' + args.master.name + '`' in machine and master_sha in machine,
          'Machine note does not identify exact selected master')
    check(not re.search(r'\\(?:emph\b|L\{\})', machine), 'Raw emph/L remains in machine Markdown')
    figures = json.loads((ROOT / 'atlas/source_figures_15.json').read_text())
    found = re.findall(r'<!-- FIGURE_INSERT_BEGIN (\d+) -->\n(.*?)<!-- FIGURE_INSERT_END \1 -->\n',
                       machine, flags=re.S)
    blocks = {int(number): block for number, block in found}
    check(len(found) == 116 and set(blocks) == set(range(1,117)), 'Machine figure inventory differs')
    for figure in figures:
        n = figure['number']
        expected = (f"### Figure {n}. {figure['title']}\n\n{figure['opening']}\n\n" +
                    f"**Reading the figure.** {figure['reading']}\n\n**Scope.** {figure['scope']}\n\n" +
                    f"[Drawing: see Figure {n} in the PDF.]\n\n")
        check(blocks[n] == expected, f'Figure {n}: export description differs from synchronized record')
    glossary = recovered.split('\nAPPENDIX I\n',1)[1].split('\nAPPENDIX J\n',1)[0]
    headwords = re.findall(r'^\*\*(.+?)\*\* — ', glossary, flags=re.M)
    check(len(headwords) == 119 and len(set(headwords)) == 119, 'Glossary does not contain119 distinct headwords')
    source_ast = parse_markdown(machine)
    expected_words, expected_formulas, raw_tex = projection(source_ast)
    check(not raw_tex, 'Raw TeX nodes could be silently dropped: ' + repr(raw_tex[:5]))
    reading = args.reading_input.read_text(encoding='utf-8')
    transformed_words, transformed_formulas, transformed_raw = projection(parse_markdown(reading))
    equal_sequence(expected_words, transformed_words, 'Navigation transform prose/code')
    equal_sequence(expected_formulas, transformed_formulas, 'Navigation transform formulas')
    check(not transformed_raw, 'Navigation transform introduced raw TeX')
    assets_report=json.loads((args.report_dir/'VECTOR_ASSETS_20.json').read_text(encoding='utf-8'))
    assets=assets_report['assets']
    check(len(assets)==121,'Expected 116 numbered plates, four inline diagrams and one construction plate')
    check({a['number'] for a in assets if a['kind']=='numbered_plate'}==set(range(1,117)),
          'Numbered vector plate inventory differs')
    check({a['section'] for a in assets if a['kind']=='inline_diagram'}=={'32.5','36.2','67.4','93.8'},
          'Inline diagram inventory differs')
    for filename,sha in assets_report['sources'].items():
        check(digest((ROOT/filename).read_bytes())==sha,'Vector source changed: '+filename)
    for a in assets:
        if a['kind']=='numbered_plate':
            f=next(f for f in figures if f['number']==a['number'])
            check(a['stable_id']==f['stable_id'],'Digital stable ID mapping differs')
    normalizations=json.loads((args.report_dir/'MATH_RENDER_NORMALIZATION_20.json').read_text(encoding='utf-8'))
    check(normalizations['count']==len(normalizations['changes'])==2,'Expected two recorded roman math style aliases')
    for change in normalizations['changes']:
        check(change['original'] in expected_formulas,'Math render alias is not in original source')
        expected_render=re.sub(r'\{\\rm\s+([^{}]+)\}',lambda m:'{\\mathrm{'+m[1]+'}}',change['original'])
        check(change['render_input']==expected_render,'Render alias changes more than roman font syntax')
    prose_normalizations=json.loads((args.report_dir/'PROSE_RENDER_NORMALIZATION_20.json').read_text(encoding='utf-8'))
    check(prose_normalizations['count']==len(prose_normalizations['changes'])==2,'Expected two prose roman wrappers')
    check({p['original'] for p in prose_normalizations['changes']}=={r'\textrm{Outcome}',r'\textrm{Stock}'},
          'Prose wrappers differ from the audited Figure 86 text')
    for change in prose_normalizations['changes']:
        check(change['original']==r'\textrm{'+change['text']+'}','Prose wrapper conversion changes its words')
    html_file = args.output_dir / (STEM + '.html')
    epub_file = args.output_dir / (STEM + '.epub')
    page = html.fromstring(html_file.read_bytes())
    html_ids = ids(page)
    navigation_ids = {'chapter-'+str(n) for n in range(1,133)} | {'appendix-'+x for x in 'abcdefghijklm'}
    navigation_ids |= {'figure-'+str(n) for n in range(1,117)}
    check(navigation_ids <= html_ids, 'HTML missing chapter/appendix/figure destinations')
    html_links = [href for href in page.xpath('//a/@href') if href.startswith('#')]
    check(all(urllib.parse.unquote(href[1:]) in html_ids for href in html_links), 'Unresolved HTML internal link')
    check(page.xpath('//head/title/text()')==['A Mathematical Theory of Opposites'],'HTML title differs')
    check(not page.xpath('//meta[translate(@name,"AUTHOR","author")="author"]'),'Unexpected HTML author metadata')
    check(page.xpath('//meta[@name="rights"]/@content')==['CC0-1.0'],'HTML rights metadata differs')
    check(page.xpath('//meta[@name="dcterms.date"]/@content')==['2026-11-20'],'HTML date differs')
    for name, expected in [('revision','20'),('source-master',args.master.name),('source-sha256',master_sha)]:
        check(page.xpath('//meta[@name="'+name+'"]/@content') == [expected], 'HTML metadata mismatch: '+name)
    def html_resource(name,src):
        check(src.startswith('data:image/svg+xml;'),'HTML SVG is not embedded')
        metadata,payload=src.split(',',1)
        return base64.b64decode(payload) if ';base64' in metadata else urllib.parse.unquote_to_bytes(payload)
    html_image_count=check_illustrations({'html':page},assets,html_resource)
    check(len(page.xpath('//*[local-name()="details" and @class="diagram-source"]'))==4,
          'Original Mermaid sources are not retained in four optional disclosures')
    html_words, html_formulas = visible_projection([page])
    equal_sequence(expected_words, html_words, 'Full HTML prose/code and formula positions')
    equal_sequence(expected_formulas, html_formulas, 'Full HTML formula source annotations')
    epub_links = 0
    with zipfile.ZipFile(epub_file) as archive:
        check(archive.testzip() is None, 'EPUB ZIP checksum error')
        check(archive.infolist()[0].filename == 'mimetype' and archive.infolist()[0].compress_type == zipfile.ZIP_STORED,
              'EPUB mimetype is not the first uncompressed entry')
        check(archive.read('mimetype') == b'application/epub+zip', 'Wrong EPUB mimetype')
        xml_parser = etree.XMLParser(resolve_entities=False, no_network=True)
        container = etree.fromstring(archive.read('META-INF/container.xml'), xml_parser)
        opf_path = container.xpath('//*[local-name()="rootfile"]/@full-path')[0]
        opf = etree.fromstring(archive.read(opf_path), xml_parser)
        manifest = {}
        for item in opf.xpath('//*[local-name()="manifest"]/*'):
            path = posixpath.normpath(posixpath.join(posixpath.dirname(opf_path), item.get('href')))
            check(path in archive.namelist(), 'EPUB manifest resource missing: '+path)
            manifest[item.get('id')] = path
        spine_paths = [manifest[item] for item in opf.xpath('//*[local-name()="spine"]/*/@idref')]
        documents = {name: etree.fromstring(archive.read(name), xml_parser)
                     for name in archive.namelist() if name.endswith(('.xhtml','.html'))}
        all_ids = {name: ids(document) for name,document in documents.items()}
        check(navigation_ids <= set().union(*all_ids.values()), 'EPUB missing destinations')
        for name, document in documents.items():
            for href in document.xpath('//@href'):
                parsed = urllib.parse.urlsplit(href)
                if parsed.scheme or parsed.netloc:
                    continue
                target = posixpath.normpath(posixpath.join(posixpath.dirname(name), urllib.parse.unquote(parsed.path))) if parsed.path else name
                check(target in archive.namelist(), 'Missing EPUB link resource: '+href)
                if parsed.fragment:
                    check(urllib.parse.unquote(parsed.fragment) in all_ids.get(target,set()), 'Missing EPUB fragment: '+href)
                epub_links += 1
        check('urn:sha256:'+master_sha in opf.xpath('//*[local-name()="identifier"]/text()'), 'EPUB source hash identifier absent')
        check(opf.xpath('//*[local-name()="title"]/text()')==['A Mathematical Theory of Opposites'],'EPUB title differs')
        check('2026-11-20' in opf.xpath('//*[local-name()="date"]/text()'), 'EPUB publication date differs')
        check('CC0 1.0 Universal (CC0-1.0)' in opf.xpath('//*[local-name()="rights"]/text()'), 'EPUB rights metadata differs')
        check(not opf.xpath('//*[local-name()="creator"]/text()'), 'Unexpected EPUB author metadata')
        def epub_resource(name,src):
            target=posixpath.normpath(posixpath.join(posixpath.dirname(name),urllib.parse.unquote(src)))
            check(target in archive.namelist(),'EPUB image missing: '+target)
            return archive.read(target)
        epub_image_count=check_illustrations(documents,assets,epub_resource)
        epub_words, epub_formulas = visible_projection([documents[path] for path in spine_paths])
    equal_sequence(expected_words, epub_words, 'Full EPUB spine prose/code and formula positions')
    equal_sequence(expected_formulas, epub_formulas, 'Full EPUB formula source annotations')
    result = {
        'revision':20, 'publication_date':'2026-11-20', 'master_file':args.master.name,
        'title':'A Mathematical Theory of Opposites','author':None,'rights':'CC0-1.0',
        'master_sha256':master_sha, 'markdown_sha256':digest(machine_bytes),
        'html_sha256':digest(html_file.read_bytes()), 'epub_sha256':digest(epub_file.read_bytes()),
        'pandoc_version':subprocess.check_output(['pandoc','--version'],text=True).splitlines()[0],
        'master_recovered_byte_for_byte':True, 'figure_descriptions_matched':116,
        'glossary_terms':119, 'unhandled_raw_tex_nodes':0, 'handled_prose_tex_wrappers':2,
        'navigation_transform_preserves_all_tokens_and_formulas':True,
        'prose_code_and_formula_position_tokens':len(expected_words), 'formulas':len(expected_formulas),
        'html_all_tokens_and_formula_annotations_equal':True, 'epub_all_tokens_and_formula_annotations_equal':True,
        'chapter_destinations':132, 'appendix_destinations':13, 'figure_destinations':116,
        'html_internal_links_checked':len(html_links), 'epub_internal_links_checked':epub_links,
        'epub_spine_documents':len(spine_paths), 'epub_zip_xml_manifest_checks':True,
        'numbered_vector_plates':116,'inline_vector_diagrams':4,'appendix_m_construction_plate':1,
        'html_embedded_svg_images':html_image_count,'epub_bundled_svg_images':epub_image_count,
        'image_alt_text_and_source_hashes_checked':True,'legacy_roman_math_render_aliases':2,
        'original_mermaid_sources_retained_in_optional_disclosures':4,
        'limitations':['No manual review in a separate EPUB reader or every browser.',
                       'MathML formulas preserve original TeX annotations; rendering depends on the reading application.',
                       'All 121 vector images are embedded and hashed; SVG display and optional source disclosures depend on the reading application.',
                       'External URLs are retained, but this audit does not test their availability.'],
    }
    (args.report_dir / 'DIGITAL_EXPORT_AUDIT_20.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
