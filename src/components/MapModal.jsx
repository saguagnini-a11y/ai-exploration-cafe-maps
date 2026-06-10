import { useEffect, useCallback } from 'react'

const MODAL_STYLE = {
  position: 'fixed',
  inset: 0,
  zIndex: 1000,
  background: 'rgba(15, 8, 2, 0.88)',
  display: 'flex',
  alignItems: 'center',
  justifyContent: 'center',
  overflow: 'auto',
  padding: '24px',
}

const CLOSE_BTN_STYLE = {
  position: 'fixed',
  top: '20px',
  right: '28px',
  zIndex: 1100,
  background: '#f2e8d0',
  border: '1.5px solid #8b6914',
  borderRadius: '50%',
  width: '40px',
  height: '40px',
  display: 'flex',
  alignItems: 'center',
  justifyContent: 'center',
  cursor: 'pointer',
  fontFamily: "'Cinzel', serif",
  fontSize: '18px',
  color: '#5a3e1b',
  lineHeight: 1,
}

const LABEL_STYLE = {
  position: 'fixed',
  top: '22px',
  left: '50%',
  transform: 'translateX(-50%)',
  zIndex: 1100,
  fontFamily: "'Cinzel', serif",
  fontSize: '11px',
  letterSpacing: '0.18em',
  textTransform: 'uppercase',
  color: '#f2e8d0',
  opacity: 0.7,
  pointerEvents: 'none',
}

export function MapModal({ MapComponent, label, onClose }) {
  const handleKey = useCallback((e) => {
    if (e.key === 'Escape') onClose()
  }, [onClose])

  useEffect(() => {
    document.addEventListener('keydown', handleKey)
    document.body.style.overflow = 'hidden'
    return () => {
      document.removeEventListener('keydown', handleKey)
      document.body.style.overflow = ''
    }
  }, [handleKey])

  return (
    <div style={MODAL_STYLE} onClick={(e) => { if (e.target === e.currentTarget) onClose() }}>
      <div style={LABEL_STYLE}>{label}</div>
      <button style={CLOSE_BTN_STYLE} onClick={onClose} aria-label="Close map">✕</button>
      <MapComponent />
    </div>
  )
}
