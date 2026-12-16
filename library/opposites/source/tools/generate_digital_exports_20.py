#!/usr/bin/env python3
"""Create Revision 20 HTML/EPUB from the reversible machine Markdown.

Run once after the final master and its page locators are settled. No source
master, figure record or reversible Markdown is changed by this command.
"""
from pathlib import Path
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import html
import zipfile
import base64

ROOT = Path(__file__).resolve().parents[1]
READER = 'markdown+raw_tex+tex_math_single_backslash+autolink_bare_uris'
STEM = 'A_Mathematical_Theory_of_Opposites_20'
sys.path.insert(0, str(ROOT / 'tools'))
from generate_vector_assets_20 import generate as generate_vector_assets, INLINE


def reading_markdown(source):
    """Add navigation semantics without rewording source text.

    The two-line chapter/appendix headings become one heading with the same
    words. Part headings in the source's content map remain map entries.
    """
    lines = source.splitlines()
    output = []
    body = False
    chapter = None
    i = 0
    while i < len(lines):
        line = lines[i]
        if line == 'INTRODUCTION':
            body = True
            output.append('# INTRODUCTION {#introduction}')
        elif line == 'CONTENT MAP — CHAPTER-LEVEL GUIDE':
            output.append('# ' + line + ' {#content-map}')
        elif body and re.fullmatch(r'CHAPTER \d+|APPENDIX [A-M]', line):
            kind, chapter = line.split()
            if i + 1 >= len(lines) or not lines[i + 1].strip():
                raise ValueError(('Missing chapter/appendix title', line))
            output.append('# ' + line + ' ' + lines[i + 1] +
                          ' {#' + kind.lower() + '-' + chapter.lower() + '}')
            i += 1
        elif body and re.match(r'^PART [IVXLCDM]+(?: — .*)?$', line):
            roman = line.split()[1]
            if line == 'PART XII':
                if lines[i + 1] != 'A LIVING METHOD OF INQUIRY':
                    raise ValueError('Unexpected Part XII title')
                line += ' ' + lines[i + 1]
                i += 1
            output.append('# ' + line + ' {#part-' + roman.lower() + '}')
            chapter = None
        elif body and line == 'REFERENCE APPENDICES':
            output.append('# ' + line + ' {#reference-appendices}')
            chapter = None
        elif body and line == 'How this book was made':
            output.append('# ' + line + ' {#how-this-book-was-made}')
            chapter = None
        elif chapter and re.match(r'^' + re.escape(chapter) + r'\.\d+(?:\.\d+)?\s+\S', line):
            section = line.split()[0]
            level = 3 if section.count('.') > 1 else 2
            output.append('#' * level + ' ' + line + ' {#section-' + section.lower() + '}')
        elif re.match(r'^### Figure \d+\.', line):
            number = re.match(r'^### Figure (\d+)\.', line).group(1)
            output.append(line + ' {#figure-' + number + '}')
        else:
            output.append(line)
        i += 1
    return '\n'.join(output) + '\n'


def run(command, label, report_dir, **kwargs):
    result = subprocess.run(command, text=True, capture_output=True, **kwargs)
    (report_dir / (label + '.stderr.txt')).write_text(result.stderr, encoding='utf-8')
    if result.returncode or result.stderr.strip():
        raise RuntimeError(f'{label}: return={result.returncode}; inspect retained stderr')
    return result.stdout


def illustrated_document(document, assets, asset_dir):
    plates = {a['number']:a for a in assets if a['kind']=='numbered_plate'}
    diagrams = {a['section']:a for a in assets if a['kind']=='inline_diagram'}
    construction = next(a for a in assets if a['kind']=='construction_plate')
    included = []
    def image(asset):
        identifier = ('plate-'+str(asset['number']) if asset['kind']=='numbered_plate' else
                      'inline-diagram-'+asset['section'].replace('.','-') if asset['kind']=='inline_diagram' else
                      'construction-plate')
        included.append(asset['filename'])
        alt=[]
        for word in asset['alt'].split():
            if alt: alt.append({'t':'Space'})
            alt.append({'t':'Str','c':word})
        return {'t':'Para','c':[{'t':'Image','c':[
            [identifier,['vector-illustration'],[['data-kind',asset['kind']]]],
            alt,[str(asset_dir/asset['filename']), '']]}]}
    result=[]
    for block in document['blocks']:
        if block['t']=='CodeBlock' and 'mermaid' in block['c'][0][1]:
            matches=[section for section,spec in INLINE.items() if spec['marker'] in block['c'][1]]
            if len(matches)!=1: raise ValueError('Unrecognized original Mermaid block')
            result.append(image(diagrams[matches[0]]))
            # Preserve the author's full original source in an optional disclosure.
            result.append({'t':'RawBlock','c':['html','<details class="diagram-source"><summary class="digital-extra">Diagram source</summary>']})
            result.append(block)
            result.append({'t':'RawBlock','c':['html','</details>']})
        else:
            result.append(block)
            if block['t']=='Header':
                identifier=block['c'][1][0]
                if identifier.startswith('figure-'):
                    result.append(image(plates[int(identifier.split('-')[1])]))
                elif identifier=='appendix-m':
                    result.append(image(construction))
    if len(included)!=121 or len(set(included))!=121:
        raise ValueError(('Illustration placement inventory differs',len(included)))
    document['blocks']=result


def normalize_rendering(document):
    changes,prose=[],[]
    def visit(node):
        if isinstance(node,dict):
            if node.get('t')=='Math':
                original=node['c'][1]
                rendered=re.sub(r'\{\\rm\s+([^{}]+)\}',lambda m:'{\\mathrm{'+m[1]+'}}',original)
                if rendered!=original:
                    changes.append({'original':original,'render_input':rendered,
                                    'reason':'Equivalent legacy roman font declaration converted to braced mathrm for MathML.'})
                    node['c'][1]=rendered
            elif node.get('t') in ('RawInline','RawBlock') and node['c'][0] in ('tex','latex'):
                original=node['c'][1]
                match=re.fullmatch(r'\\textrm\{([^{}]+)\}',original)
                if not match: raise ValueError(('Unhandled raw TeX in digital reading text',original))
                prose.append({'original':original,'text':match[1],
                              'reason':'Prose roman font wrapper unwrapped without dropping its text.'})
                node.clear()
                node.update({'t':'Str','c':match[1]})
            elif 'c' in node: visit(node['c'])
        elif isinstance(node,list):
            for item in node: visit(item)
    visit(document['blocks'])
    if len(changes)!=2:
        raise ValueError(('Expected exactly two legacy roman declarations in figure formulas',len(changes)))
    if len(prose)!=2 or {p['text'] for p in prose}!={'Outcome','Stock'}:
        raise ValueError(('Unexpected prose TeX wrapper inventory',prose))
    return changes,prose


def embed_html_images(document):
    def visit(node):
        if isinstance(node,dict):
            if node.get('t')=='Image':
                data=Path(node['c'][2][0]).read_bytes()
                node['c'][2][0]='data:image/svg+xml;base64,'+base64.b64encode(data).decode('ascii')
            elif 'c' in node: visit(node['c'])
        elif isinstance(node,list):
            for item in node: visit(item)
    visit(document['blocks'])


def restore_original_annotations(html_file, epub_file, changes):
    def restore(text):
        for change in changes:
            rendered=html.escape(change['render_input'],quote=False)
            original=html.escape(change['original'],quote=False)
            text=text.replace('<annotation encoding="application/x-tex">'+rendered+'</annotation>',
                              '<annotation encoding="application/x-tex">'+original+'</annotation>')
        return text
    html_file.write_text(restore(html_file.read_text(encoding='utf-8')),encoding='utf-8')
    temporary=epub_file.with_suffix('.restored.epub')
    with zipfile.ZipFile(epub_file) as source,zipfile.ZipFile(temporary,'w') as target:
        for item in source.infolist():
            data=source.read(item.filename)
            if item.filename.endswith(('.html','.xhtml')):
                data=restore(data.decode('utf-8')).encode('utf-8')
            target.writestr(item,data)
    temporary.replace(epub_file)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--master', default=os.environ.get('AMTO_MASTER'))
    parser.add_argument('--output-dir', type=Path, default=ROOT / 'digital')
    parser.add_argument('--report-dir', type=Path, default=ROOT / 'reports/digital_exports_20')
    args = parser.parse_args()
    default = ROOT / 'source/A_Mathematical_Theory_of_Opposites_Master_20_final.txt'
    if not default.exists():
        default = ROOT / 'source/A_Mathematical_Theory_of_Opposites_Master_20.txt'
    master = (ROOT / args.master).resolve() if args.master else default
    master_hash = hashlib.sha256(master.read_bytes()).hexdigest()
    expected_hash = os.environ.get('AMTO_MASTER_SHA256')
    if expected_hash and master_hash != expected_hash:
        raise ValueError('Selected master does not match AMTO_MASTER_SHA256')
    source = (ROOT / 'text' / (STEM + '.md')).read_text(encoding='utf-8')
    recovered=re.sub(r'\ASPDX-License-Identifier: CC0-1.0\n<!-- MACHINE_NOTE_BEGIN -->.*?<!-- MACHINE_NOTE_END -->\n\n',
                     '',source,count=1,flags=re.S)
    recovered=re.sub(r'<!-- FIGURE_INSERT_BEGIN \d+ -->\n.*?<!-- FIGURE_INSERT_END \d+ -->\n',
                     '',recovered,flags=re.S)
    if recovered.encode('utf-8')!=master.read_bytes():
        raise ValueError('Machine Markdown does not recover the selected master; run the machine exporter for that master first.')
    args.output_dir.mkdir(parents=True, exist_ok=True)
    args.report_dir.mkdir(parents=True, exist_ok=True)
    transformed = reading_markdown(source)
    with tempfile.TemporaryDirectory(prefix='amto20-digital-') as temporary:
        temporary = Path(temporary)
        input_file = temporary / 'reading.md'
        input_file.write_text(transformed, encoding='utf-8')
        ast_text = run(['pandoc', str(input_file), '-f', READER, '-t', 'json'],
                       'reading_parse', args.report_dir)
        document = json.loads(ast_text)
        asset_dir=temporary/'assets'
        figures=json.loads((ROOT/'atlas/source_figures_15.json').read_text(encoding='utf-8'))
        assets=generate_vector_assets(asset_dir,args.report_dir,figures)
        illustrated_document(document,assets,asset_dir)
        changes,prose=normalize_rendering(document)
        (args.report_dir/'MATH_RENDER_NORMALIZATION_20.json').write_text(
            json.dumps({'count':len(changes),'changes':changes,
                        'scope':'Digital rendering intermediate only; original annotations restored in HTML and EPUB. Source master, records and reversible Markdown unchanged.'},indent=2)+'\n',encoding='utf-8')
        (args.report_dir/'PROSE_RENDER_NORMALIZATION_20.json').write_text(
            json.dumps({'count':len(prose),'changes':prose,
                        'scope':'Digital rendering AST only; prose words retained. Source records and reversible Markdown unchanged.'},indent=2)+'\n',encoding='utf-8')
        document['meta'].update({key: {'t': 'MetaString', 'c': value} for key, value in {
            'title': 'A Mathematical Theory of Opposites',
            'lang': 'en-US', 'date': '2026-11-20',
            'rights': 'CC0 1.0 Universal (CC0-1.0)',
            'identifier': 'urn:sha256:' + master_hash,
            'source': master.name,
        }.items()})
        ast_file = temporary / 'reading.json'
        ast_file.write_text(json.dumps(document, ensure_ascii=False), encoding='utf-8')
        embed_html_images(document)
        html_ast_file=temporary/'reading_html.json'
        html_ast_file.write_text(json.dumps(document,ensure_ascii=False),encoding='utf-8')
        header = temporary / 'metadata.html'
        css = ROOT / 'tools/digital_export_20.css'
        header.write_text('<meta name="revision" content="20">\n' +
                          '<meta name="source-master" content="' + master.name + '">\n' +
                          '<meta name="source-sha256" content="' + master_hash + '">\n' +
                          '<meta name="rights" content="CC0-1.0">\n<style>\n'+
                          css.read_text(encoding='utf-8')+'\n</style>\n', encoding='utf-8')
        base = ['pandoc', str(ast_file), '-f', 'json', '--standalone', '--mathml',
                '--toc-depth=1', '--wrap=none','--section-divs']
        html_base=base.copy()
        html_base[1]=str(html_ast_file)
        run(html_base + ['-t', 'html5', '--toc',
                    '--include-in-header=' + str(header),
                    '-o', str(args.output_dir / (STEM + '.html'))],
            'html', args.report_dir)
        run(base + ['-t', 'epub3', '--split-level=1', '--epub-title-page=false','--css='+str(css),
                    '-o', str(args.output_dir / (STEM + '.epub'))],
            'epub', args.report_dir)
        restore_original_annotations(args.output_dir/(STEM+'.html'),
                                     args.output_dir/(STEM+'.epub'),changes)
        audit = [sys.executable, '-I', str(ROOT / 'tools/verify_digital_exports_20.py'),
                 '--master', str(master), '--reading-input', str(input_file),
                 '--output-dir', str(args.output_dir), '--report-dir', str(args.report_dir)]
        result = subprocess.run(audit, text=True, capture_output=True)
        (args.report_dir / 'verification.console.txt').write_text(result.stdout + result.stderr,
                                                                 encoding='utf-8')
        print(result.stdout, end='')
        if result.returncode:
            raise RuntimeError('Digital export verification failed; see retained report')


if __name__ == '__main__':
    main()
