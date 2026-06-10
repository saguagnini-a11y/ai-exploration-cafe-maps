#!/usr/bin/env python3
"""Convert expedition_map.html to ExpeditionMap.jsx with onSelectTerritory prop."""

import re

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

with open('/Users/saraguagnini/ai-transform-space/expedition_map.html', 'r') as f:
    html = f.read()

# Extract SVG
m = re.search(r'(<svg .*?</svg>)', html, re.DOTALL)
svg = m.group(1)

# Extract data
m2 = re.search(r'const data = (\{.*?\});\s*\nfunction', html, re.DOTALL)
data_str = m2.group(1)

# Apply attribute conversions
for html_attr, jsx_attr in ATTR_MAP.items():
    svg = re.sub(rf'\b{re.escape(html_attr)}=', f'{jsx_attr}=', svg)
svg = re.sub(r'\bclass="', 'className="', svg)
# onclick → onClick for pins
svg = re.sub(
    r'onclick="openSidebar\(\'([^\']+)\'\)"',
    r"onClick={() => openSidebar('\1')}",
    svg
)
svg = re.sub(r'onclick="closeSidebar\(\)"', 'onClick={closeSidebar}', svg)

# Add onClick+cursor to each territory wedge path
# Territory order matches comments in SVG: pablo, maria, eric, srishti, josh, nina, marco
TERRITORY_MAP = {
    'Pablo / Time Economy': 'table06',
    'Maria / Learning Landscape': 'table01',
    'Eric / Ownership Gap': 'table02',
    'Srishti / Delegation Dilemma': 'table05',
    'Josh / Measurement Maze': 'table03',
    'Nina / The Interior': 'table07',
    'Marco / Unbundled Facilitation': 'table04',
}

for comment_key, table_id in TERRITORY_MAP.items():
    # Find the path immediately after the comment line and add onClick
    svg = re.sub(
        rf'(<!-- ===== TERRITORY WEDGES ===== -->.*?<!-- {re.escape(comment_key)}[^\n]*\n)(<path )',
        lambda m, tid=table_id: m.group(1) + f'<path onClick={{() => onSelectTerritory(\'{tid}\')}} style={{{{cursor:\'pointer\'}}}} ',
        svg,
        flags=re.DOTALL
    )

# Also add onClick to all 7 territory paths by targeting their fill colors (more reliable)
# Map fill colors to territory IDs
FILL_TO_TABLE = {
    '#c8b870': 'table06',  # Pablo
    '#b0c880': 'table01',  # Maria
    '#c8a840': 'table02',  # Eric
    '#c0b880': 'table05',  # Srishti
    '#c0b068': 'table03',  # Josh
    '#7a9868': 'table07',  # Nina
    '#c0b060': 'table04',  # Marco
}

for fill, tid in FILL_TO_TABLE.items():
    # Add onClick to path with this fill, only if not already present
    pattern = rf'(<path )((?!onClick)[^>]*?fill="{re.escape(fill)}"[^>]*?)(/?>)'
    replacement = rf'\1onClick={{() => onSelectTerritory(\'{tid}\')}} style={{{{cursor:\'pointer\'}}}} \2\3'
    svg = re.sub(pattern, replacement, svg)

component = f'''import {{ useState }} from 'react'
import './maps.css'

const LANDMARK_DATA = {data_str}

export function ExpeditionMap({{ onSelectTerritory = () => {{}} }}) {{
  const [activePin, setActivePin] = useState(null)
  const openSidebar = (id) => setActivePin(id)
  const closeSidebar = () => setActivePin(null)
  const d = activePin ? LANDMARK_DATA[activePin] : null

  return (
    <div className="map-wrapper expedition-wrapper">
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
        <div className="sidebar-footer">AI Fieldwork Expedition · AI Exploration Café</div>
      </div>
    </div>
  )
}}
'''

out = '/Users/saraguagnini/ai-exploration-cafe-maps/src/maps/ExpeditionMap.jsx'
with open(out, 'w') as f:
    f.write(component)
print('✓ ExpeditionMap.jsx')
