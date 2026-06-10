#!/usr/bin/env python3
"""Convert AI Exploration Café HTML map files to React JSX components."""

import re, os, sys

# SVG presentation attributes → JSX camelCase
ATTR_MAP = {
    'stroke-width': 'strokeWidth',
    'stroke-dasharray': 'strokeDasharray',
    'stroke-dashoffset': 'strokeDashoffset',
    'stroke-linecap': 'strokeLinecap',
    'stroke-linejoin': 'strokeLinejoin',
    'stroke-miterlimit': 'strokeMiterlimit',
    'stroke-opacity': 'strokeOpacity',
    'fill-opacity': 'fillOpacity',
    'fill-rule': 'fillRule',
    'clip-rule': 'clipRule',
    'clip-path': 'clipPath',
    'font-family': 'fontFamily',
    'font-size': 'fontSize',
    'font-weight': 'fontWeight',
    'font-style': 'fontStyle',
    'letter-spacing': 'letterSpacing',
    'text-anchor': 'textAnchor',
    'dominant-baseline': 'dominantBaseline',
    'stop-color': 'stopColor',
    'stop-opacity': 'stopOpacity',
    'flood-color': 'floodColor',
    'flood-opacity': 'floodOpacity',
    'color-interpolation-filters': 'colorInterpolationFilters',
}

def to_jsx_attrs(svg):
    """Convert hyphenated SVG attrs to camelCase, class→className, onclick→onClick."""
    for html, jsx in ATTR_MAP.items():
        svg = re.sub(rf'\b{re.escape(html)}=', f'{jsx}=', svg)
    # class → className (only on elements, not inside strings)
    svg = re.sub(r'\bclass="', 'className="', svg)
    # onclick="openSidebar('id')" → onClick={() => openSidebar('id')}
    svg = re.sub(
        r'onclick="openSidebar\(\'([^\']+)\'\)"',
        r"onClick={() => openSidebar('\1')}",
        svg
    )
    # onclick="closeSidebar()" → onClick={closeSidebar}
    svg = re.sub(r'onclick="closeSidebar\(\)"', 'onClick={closeSidebar}', svg)
    # xmlns on svg element is fine, keep it
    return svg

def extract_svg(html):
    m = re.search(r'(<svg id="map-svg".*?</svg>)', html, re.DOTALL)
    return m.group(1) if m else ''

def extract_data(html):
    m = re.search(r'const data = (\{.*?\});\s*\nfunction', html, re.DOTALL)
    return m.group(1) if m else '{}'

def extract_footer(html):
    m = re.search(r'<div id="sidebar-footer">([^<]+)</div>', html)
    return m.group(1).strip() if m else 'AI Exploration Café'

def extract_title(html):
    m = re.search(r'<title>([^<]+)</title>', html)
    return m.group(1).strip() if m else 'Map'

FILES = {
    'table01_maria_campillo.html':  ('Table01MariaCampillo',  'Table I · Maria Campillo'),
    'table02_eric_grant.html':      ('Table02EricGrant',      'Table II · Eric Grant'),
    'table03_josh_cavalier.html':   ('Table03JoshCavalier',   'Table III · Josh Cavalier'),
    'table04_marco_van_hout.html':  ('Table04MarcoVanHout',   'Table IV · Marco van Hout'),
    'table05_srishti_sehgal.html':  ('Table05SrishtiSehgal',  'Table V · Srishti Sehgal'),
    'table06_pablo_alvarez.html':   ('Table06PabloAlvarez',   'Table VI · Pablo Alvarez'),
    'table07_nina_pavlovska.html':  ('Table07NinaPavlovska',  'Table VII · Nina Pavlovska'),
}

COMPONENT_TEMPLATE = '''import {{ useState }} from 'react'
import './maps.css'

const LANDMARK_DATA = {data}

export function {name}() {{
  const [activePin, setActivePin] = useState(null)
  const openSidebar = (id) => setActivePin(id)
  const closeSidebar = () => setActivePin(null)
  const d = activePin ? LANDMARK_DATA[activePin] : null

  return (
    <div className="map-wrapper">
      {svg}
      <div className={{`map-sidebar${{activePin ? ' open' : ''}}`}}>
        <button className="sidebar-close" onClick={{closeSidebar}}>✕</button>
        <div className="sidebar-inner">
          {{d && (
            <>
              <div className="s-tag">{{d.tag}}</div>
              <div className="s-title">{{d.title}}</div>
              <div className="s-desc">{{d.desc}}</div>
              <div className="s-quote">{{d.quote}}</div>
              <div className="s-tension-label">⚡ Tension</div>
              <div className="s-tension">{{d.tension}}</div>
            </>
          )}}
        </div>
        <div className="sidebar-footer">{footer}</div>
      </div>
    </div>
  )
}}
'''

SRC_DIR = '/Users/saraguagnini/ai-transform-space'
OUT_DIR = '/Users/saraguagnini/ai-exploration-cafe-maps/src/maps'

for filename, (comp_name, _label) in FILES.items():
    path = os.path.join(SRC_DIR, filename)
    with open(path, 'r') as f:
        html = f.read()

    svg_raw = extract_svg(html)
    svg_jsx = to_jsx_attrs(svg_raw)
    data_str = extract_data(html)
    footer = extract_footer(html)

    # Indent svg for readability inside JSX
    svg_indented = '\n      '.join(svg_jsx.split('\n'))

    component = COMPONENT_TEMPLATE.format(
        name=comp_name,
        data=data_str,
        svg=svg_indented,
        footer=footer,
    )

    out_path = os.path.join(OUT_DIR, f'{comp_name}.jsx')
    with open(out_path, 'w') as f:
        f.write(component)
    print(f'✓ {comp_name}.jsx')

print('Done.')
