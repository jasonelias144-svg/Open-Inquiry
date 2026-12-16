#!/usr/bin/env python3
"""Derive digital SVG assets from the publication's existing vector sources."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import fitz

ROOT = Path(__file__).resolve().parents[1]
INLINE = {
    '32.5': {'chapter':32, 'marker':'M["Mira"]',
             'alt':'Typed relation network. Mira sends to and trusts Sol; Sol has an approval-condition relation to Mira. Mira supports proposal p and Sol opposes it. Five typed connections summarize six event records.'},
    '36.2': {'chapter':36, 'marker':'w["Assembly w"]',
             'alt':'Immediate component structure. Assembly w points to module m and component c. Module m points to components a and b. Arrows show immediate components, not all indirect descendants.'},
    '67.4': {'chapter':67, 'marker':'H["H"] --- A["A"]',
             'alt':'Inclusion covers in the selected sublattice. H is above four incomparable atoms A, D, B, and C; each atom is above the zero subspace. Lines show inclusion covers, without directional arrows.'},
    '93.8': {'chapter':93, 'marker':'C["Carrier x(t)"]',
             'alt':'Signal routing with feedback. Carrier x(t) and control m(t) enter Multiply, followed by Filter F, Sum, and output y(t). A branch from the output passes through delay T and gain g, then returns to Sum.'},
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def svg_from_page(page, destination):
    # Glyph outlines avoid dependence on the e-reader's installed font set.
    svg = page.get_svg_image(text_as_path=True)
    if '<path' not in svg or '<image' in svg:
        raise ValueError('Expected a vector-only asset: ' + str(destination))
    destination.write_text(svg, encoding='utf-8')
    return {'svg_sha256':digest(destination.read_bytes()),
            'svg_bytes':destination.stat().st_size,
            'width_pt':page.rect.width, 'height_pt':page.rect.height,
            'vector_paths':svg.count('<path'), 'raster_images':0}


def generate(asset_dir, report_dir, figures):
    asset_dir.mkdir(parents=True, exist_ok=True)
    report_dir.mkdir(parents=True, exist_ok=True)
    stable = {f['stable_id']:f for f in figures}
    if set(stable) != set(range(1,5)) | set(range(13,125)):
        raise ValueError('Unexpected stable figure inventory')
    assets, sources = [], {}
    for filename, first_id, count in [
        ('TOO_pilot_figures_public_08.pdf',1,4),
        ('TOO_numbered_figures_public_08.pdf',13,112),
    ]:
        source = ROOT / 'assets' / filename
        sources[str(source.relative_to(ROOT))] = digest(source.read_bytes())
        with fitz.open(source) as document:
            if len(document) != count:
                raise ValueError('Unexpected plate count: '+filename)
            for offset, page in enumerate(document):
                figure = stable[first_id + offset]
                number = figure['number']
                header = re.search(r'FIGURE\s+(\d+)\b', page.get_text()[:250], re.I)
                if not header or int(header[1]) != number:
                    raise ValueError(('Plate header differs from stable-ID mapping', filename, offset+1, number))
                name = f'figure_{number:03d}.svg'
                # The full description follows the image in the reader edition.
                alt = 'Figure '+str(number)+'. '+figure['title']+'. The full reading and scope follow this plate.'
                assets.append({'kind':'numbered_plate', 'number':number,
                               'stable_id':figure['stable_id'], 'filename':name,
                               'source_file':str(source.relative_to(ROOT)),
                               'source_page':offset+1, 'alt':alt,
                               **svg_from_page(page, asset_dir/name)})
    layout = (ROOT / 'too_layout_20.tex').read_text(encoding='utf-8')
    sources['too_layout_20.tex']=digest((ROOT/'too_layout_20.tex').read_bytes())
    start = layout.index('\\tikzset{')
    end_marker = 'TOO diagram label/.style={font=\\footnotesize\\sffamily,inner sep=2pt}}'
    end = layout.index(end_marker, start) + len(end_marker)
    styles = layout[start:end]
    preamble = r'''\documentclass[11pt,tikz,border=6pt]{standalone}
\usepackage{fontspec}
\setmainfont{DejaVu Serif}
\setsansfont{DejaVu Sans}
\usepackage{unicode-math}
\setmathfont{STIXTwoMath-Regular.otf}
\usetikzlibrary{arrows.meta,positioning,calc}
'''
    body = []
    for section, spec in INLINE.items():
        source = ROOT / 'diagrams' / f'inline_{spec["chapter"]}_19.tex'
        sources[str(source.relative_to(ROOT))] = digest(source.read_bytes())
        text = source.read_text(encoding='utf-8')
        picture = re.search(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}',text,re.S)
        if not picture:
            raise ValueError('Missing original TikZ drawing: '+str(source))
        body.append(picture[0])
    tex = report_dir / 'inline_diagrams_20.tex'
    tex.write_text(preamble + styles + '\n\\begin{document}\n' +
                   '\n'.join(body) + '\n\\end{document}\n', encoding='utf-8')
    result = subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error',
                             '-output-directory='+str(report_dir),str(tex)],
                            text=True,capture_output=True,cwd=ROOT)
    (report_dir/'inline_diagrams_20.console.txt').write_text(result.stdout+result.stderr,encoding='utf-8')
    if result.returncode:
        raise RuntimeError('Inline vector diagram compilation failed; see retained log')
    with fitz.open(report_dir/'inline_diagrams_20.pdf') as document:
        if len(document) != 4:
            raise ValueError('Expected four standalone diagram pages')
        for offset,(section,spec) in enumerate(INLINE.items()):
            name = 'inline_'+section.replace('.','_')+'.svg'
            assets.append({'kind':'inline_diagram','section':section,
                           'filename':name,'alt':spec['alt'],
                           'source_file':f'diagrams/inline_{spec["chapter"]}_19.tex',
                           'compiled_page':offset+1,
                           **svg_from_page(document[offset],asset_dir/name)})
    source = ROOT/'assets/TOO_taijitu_construction_plate_11.pdf'
    sources[str(source.relative_to(ROOT))] = digest(source.read_bytes())
    with fitz.open(source) as document:
        if len(document) != 1:
            raise ValueError('Expected one Appendix M construction plate')
        name='appendix_m_construction.svg'
        assets.append({'kind':'construction_plate','filename':name,
                       'source_file':str(source.relative_to(ROOT)),'source_page':1,
                       'alt':'Appendix M construction plate. A unit circle contains two semicircular lobes and two smaller eyes. Coordinate equations, radius ratios, areas, and the half-turn exchanging the two regions are shown; the S-curve consists of circular arcs.',
                       **svg_from_page(document[0],asset_dir/name)})
    report={'revision':20,'numbered_plates':116,'inline_diagrams':4,'construction_plates':1,
            'sources':sources,'assets':assets,
            'pymupdf_version':fitz.VersionBind,
            'xelatex_version':subprocess.check_output(['xelatex','--version'],text=True).splitlines()[0],
            'inline_pdf_sha256':digest((report_dir/'inline_diagrams_20.pdf').read_bytes()),
            'inline_tex_sha256':digest(tex.read_bytes()),
            'method':'Full public vector PDF pages matched by stable source ID and current reading number; four unchanged TikZ drawings compiled with current diagram styles; glyph outlines retain embedded type shapes.'}
    (report_dir/'VECTOR_ASSETS_20.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    return assets
