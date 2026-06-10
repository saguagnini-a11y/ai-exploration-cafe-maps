import { useState } from 'react'
import {
  ExpeditionMap,
  Table01MariaCampillo,
  Table02EricGrant,
  Table03JoshCavalier,
  Table04MarcoVanHout,
  Table05SrishtiSehgal,
  Table06PabloAlvarez,
  Table07NinaPavlovska,
} from './maps'
import { MapModal } from './components/MapModal'
import './App.css'

const TABLE_MAP = {
  table01: { Component: Table01MariaCampillo, label: 'Table I · Maria Campillo · The Learning Landscape' },
  table02: { Component: Table02EricGrant,     label: 'Table II · Eric Grant · The Ownership Gap' },
  table03: { Component: Table03JoshCavalier,  label: 'Table III · Josh Cavalier · The Measurement Maze' },
  table04: { Component: Table04MarcoVanHout,  label: 'Table IV · Marco van Hout · The Unbundled Facilitation' },
  table05: { Component: Table05SrishtiSehgal, label: 'Table V · Srishti Sehgal · The Delegation Dilemma' },
  table06: { Component: Table06PabloAlvarez,  label: 'Table VI · Pablo Alvarez · The Time Economy' },
  table07: { Component: Table07NinaPavlovska, label: 'Table VII · Nina Pavlovska · The Interior' },
}

export default function App() {
  const [activeTable, setActiveTable] = useState(null)

  const handleSelectTerritory = (tableId) => {
    setActiveTable(tableId)
  }

  const active = activeTable ? TABLE_MAP[activeTable] : null

  return (
    <div className="app-root">
      <header className="app-header">
        <h1>AI Fieldwork Expedition</h1>
        <p>Click any territory to explore its map · AI Exploration Café · June 2025</p>
      </header>

      <main className="app-main">
        <ExpeditionMap onSelectTerritory={handleSelectTerritory} />
      </main>

      {active && (
        <MapModal
          MapComponent={active.Component}
          label={active.label}
          onClose={() => setActiveTable(null)}
        />
      )}
    </div>
  )
}
