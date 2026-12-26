"""Shared design system and reusable UI helpers for RouteShield.

Modern light operations-analytics design system:
- Canvas:     #F8FAFC (cool slate-white primary backdrop)
- Surface:    #FFFFFF (crisp elevated cards, tables, and controls)
- Subtle:     #F1F5F9 (soft utility strips & secondary backgrounds)
- Borders:    #E2E8F0 (hairline dividers), #CBD5E1 (interactive focus)
- Accent:     #0F766E (deep slate-teal — reliable, logistics-focused identity)
- Typography: #0F172A (deep navy-slate primary), #334155 (body), #64748B (muted)
- Semantic:   #047857 (low/on-time), #B45309 (medium/caution), #BE123C (high/late)
- Fonts:      Plus Jakarta Sans (display/KPIs), Inter (UI/body), JetBrains Mono (codes)

All HTML builders are pure functions that escape inserted strings so they
remain safe and unit-testable without Streamlit.
"""

from __future__ import annotations

from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from html import escape
from pathlib import Path
from typing import Any

import plotly.graph_objects as go
import streamlit as st

_LOGO_PATH = Path(__file__).resolve().parent.parent / "assets" / "logo.svg"

# ---------------------------------------------------------------------------
# Design tokens
# ---------------------------------------------------------------------------
BG_APP = "#F8FAFC"
BG_SURFACE = "#FFFFFF"
BG_ELEVATED = "#F1F5F9"
CARD_BORDER = "#E2E8F0"
BORDER_STRONG = "#CBD5E1"
PAPER = BG_SURFACE

# Primary accent & semantic palette
ACCENT = "#0F766E"
ACCENT_HOVER = "#115E59"
NAVY = "#0F172A"
TEAL = ACCENT  # primary RouteShield accent alias
GOLD = "#334155"  # neutral slate alias for reference lines
AMBER = "#B45309"
RED = "#BE123C"
GREEN = "#047857"
INK = "#0F172A"
TEXT_SECONDARY = "#334155"
SLATE = "#64748B"
GRID = "#E2E8F0"

FONT_BODY = "Inter, system-ui, -apple-system, sans-serif"
FONT_DISPLAY = "Plus Jakarta Sans, Inter, system-ui, sans-serif"
FONT_MONO = "JetBrains Mono, ui-monospace, monospace"

# tone -> (text color, soft fill, subtle border)
TONES: dict[str, tuple[str, str, str]] = {
    "problem": (RED, "#FFF1F2", "#FECDD3"),
    "caution": (AMBER, "#FFFBEB", "#FDE68A"),
    "good": (GREEN, "#ECFDF5", "#A7F3D0"),
    "neutral": (ACCENT, "#F0FDFA", "#99F6E4"),
    "gold": (TEXT_SECONDARY, "#F1F5F9", CARD_BORDER),
}


def tone_colors(tone: str) -> tuple[str, str, str]:
    """Return (text, subtle background, border) colors for a tone."""
    return TONES.get(tone, TONES["neutral"])


def tone_for_probability(probability: float) -> str:
    """Map a late probability to a tone using consistent risk boundaries."""
    if probability >= 0.70:
        return "problem"
    if probability >= 0.40:
        return "caution"
    return "good"


def tone_for_category(category: str) -> str:
    """Map a risk category label to its semantic tone."""
    lower = category.lower()
    if "critical" in lower or "high" in lower:
        return "problem"
    if "medium" in lower:
        return "caution"
    if "low" in lower:
        return "good"
    return "neutral"


def _e(text: object) -> str:
    return escape(str(text), quote=True)


def _load_logo_svg() -> str:
    if _LOGO_PATH.exists():
        return _LOGO_PATH.read_text(encoding="utf-8").strip()
    return (
        '<svg width="34" height="34" viewBox="0 0 34 34" fill="none" '
        'xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
        '<rect width="34" height="34" rx="9" fill="#0F172A"/>'
        '<path d="M17 6.5L26 10.1V16.8C26 22.1 22.2 26.2 17 27.9C11.8 26.2 8 22.1 8 16.8V10.1L17 6.5Z" '
        'stroke="#2DD4BF" stroke-width="1.9" stroke-linejoin="round"/>'
        '<path d="M12.5 19.2L15.8 15.8L18.2 18.2L22 13.5" stroke="#FFFFFF" '
        'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
        "</svg>"
    )


# ---------------------------------------------------------------------------
# CSS — RouteShield modern slate-teal analytics shell
# ---------------------------------------------------------------------------
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap');

:root {
  --bg: #f8fafc;
  --surface: #ffffff;
  --band: #f1f5f9;
  --line: #e2e8f0;
  --line-strong: #cbd5e1;
  --accent: #0f766e;
  --accent-hover: #115e59;
  --accent-soft: #f0fdfa;
  --accent-border: #99f6e4;
  --ink: #0f172a;
  --text-2: #334155;
  --muted: #64748b;
  --red: #be123c;
  --amber: #b45309;
  --green: #047857;
}

.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
  background: var(--bg);
  color: var(--ink);
}

/* Hide Streamlit's default empty sidebar chrome — primary nav lives in the top bar */
[data-testid="stSidebar"],
[data-testid="stSidebarCollapsedControl"],
[data-testid="collapsedControl"] {
  display: none !important;
}

/* Minimal translucent top utility bar */
[data-testid="stHeader"] {
  background: rgba(248, 250, 252, 0.94);
  backdrop-filter: blur(8px);
  height: 2.4rem;
  border-bottom: none;
}

html, body, p, li, label, .stMarkdown, [data-testid="stWidgetLabel"] {
  font-family: 'Inter', system-ui, -apple-system, sans-serif;
  color: var(--text-2);
  font-size: 14px;
  line-height: 1.6;
}

h1, h2, h3, h4, h5 {
  font-family: 'Plus Jakarta Sans', 'Inter', system-ui, sans-serif !important;
  letter-spacing: -0.025em;
  color: var(--ink) !important;
  font-weight: 700 !important;
}

h2 {
  font-size: 19px !important;
  margin-top: 1.9rem !important;
  margin-bottom: 0.5rem !important;
}

h3 {
  font-size: 15px !important;
  margin-top: 1.15rem !important;
  margin-bottom: 0.3rem !important;
}

/* Centered wide application container */
.block-container,
[data-testid="stMainBlockContainer"] {
  padding-top: 2.5rem !important;
  padding-bottom: 4rem !important;
  padding-left: 2.5rem !important;
  padding-right: 2.5rem !important;
  max-width: 1280px;
}

/* ---- Brand Header Shell ---- */
.rs-topbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  padding: 10px 18px;
  margin-bottom: 10px;
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 10px;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
}
.rs-topbar-left {
  display: flex;
  align-items: center;
  gap: 12px;
}
.rs-topbar-logo {
  display: flex;
  align-items: center;
  flex-shrink: 0;
}
.rs-topbar-brand {
  display: flex;
  align-items: baseline;
  gap: 10px;
  flex-wrap: wrap;
}
.rs-topbar-name {
  font: 800 18.5px/1.1 'Plus Jakarta Sans', system-ui, sans-serif;
  letter-spacing: -0.03em;
  color: var(--ink);
}
.rs-topbar-tag {
  font: 500 12.5px/1.2 'Inter', system-ui, sans-serif;
  color: var(--muted);
  border-left: 1px solid var(--line);
  padding-left: 10px;
}
.rs-topbar-meta {
  display: flex;
  align-items: center;
  gap: 8px;
}
.rs-status-pill {
  font: 500 11.5px 'JetBrains Mono', monospace;
  color: var(--accent);
  background: var(--accent-soft);
  border: 1px solid var(--accent-border);
  border-radius: 999px;
  padding: 4px 11px;
  white-space: nowrap;
}

/* Horizontal pill/tab navigation powered by accessible st.radio */
div[class*="st-key-rs_page"] {
  width: 100%;
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 10px;
  padding: 4px 10px;
  margin-bottom: 18px;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.025);
}
div[class*="st-key-rs_page"] [role="radiogroup"] {
  display: flex !important;
  flex-direction: row !important;
  flex-wrap: wrap !important;
  gap: 4px !important;
  width: 100% !important;
  align-items: center;
}
div[class*="st-key-rs_page"] [role="radiogroup"] label {
  background: transparent !important;
  border: 1px solid transparent !important;
  border-radius: 7px !important;
  padding: 7px 13px !important;
  margin: 0 !important;
  cursor: pointer;
  gap: 0 !important;
  transition: background-color 120ms ease, color 120ms ease, border-color 120ms ease;
}
/* Hide ONLY the visual radio bullet while preserving sr-only input */
div[class*="st-key-rs_page"] [role="radiogroup"] label[data-testid="stRadioOption"] > div > div:not([data-testid="stMarkdownContainer"]),
div[class*="st-key-rs_page"] [role="radiogroup"] label > div > div:first-child:not([data-testid="stMarkdownContainer"]) {
  display: none !important;
}
div[class*="st-key-rs_page"] [role="radiogroup"] label > div {
  gap: 0 !important;
}
div[class*="st-key-rs_page"] [role="radiogroup"] label p {
  font-family: 'Inter', system-ui, sans-serif !important;
  font-size: 13px !important;
  font-weight: 500 !important;
  color: var(--muted) !important;
  margin: 0 !important;
  white-space: nowrap;
}
div[class*="st-key-rs_page"] [role="radiogroup"] label:hover {
  background: var(--band) !important;
}
div[class*="st-key-rs_page"] [role="radiogroup"] label:hover p {
  color: var(--ink) !important;
}
div[class*="st-key-rs_page"] [role="radiogroup"] label[data-testid="stRadioOption"][data-selected="true"],
div[class*="st-key-rs_page"] [role="radiogroup"] label:has(input:checked) {
  background: var(--accent) !important;
  border-color: var(--accent) !important;
}
div[class*="st-key-rs_page"] [role="radiogroup"] label[data-testid="stRadioOption"][data-selected="true"] p,
div[class*="st-key-rs_page"] [role="radiogroup"] label:has(input:checked) p {
  color: #FFFFFF !important;
  font-weight: 600 !important;
}

/* Inline global controls band (analytical pages) */
div[class*="st-key-rs_controls_bar"] {
  background: var(--surface);
  border: 1px solid var(--line);
  border-left: 3px solid var(--accent);
  border-radius: 8px;
  padding: 10px 18px 8px 18px;
  margin: -4px 0 22px 0;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.025);
}
div[class*="st-key-rs_controls_bar"] [data-testid="stWidgetLabel"] p {
  font-size: 11px !important;
  font-weight: 600 !important;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--muted) !important;
  margin-bottom: 2px;
}
div[class*="st-key-rs_scope_radio"] [role="radiogroup"] {
  gap: 14px !important;
}
div[class*="st-key-rs_scope_radio"] label p {
  font-size: 13px !important;
  color: var(--ink) !important;
  white-space: nowrap;
}

/* Page header */
.ld-header {
  padding: 4px 0 16px 0;
  margin: 0 0 20px 0;
  border-bottom: 1px solid var(--line);
}
.ld-eyebrow {
  font: 600 11px 'JetBrains Mono', monospace;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--accent);
  margin-bottom: 6px;
}
.ld-headline {
  font: 700 28px/1.18 'Plus Jakarta Sans', 'Inter', system-ui, sans-serif;
  letter-spacing: -0.03em;
  color: var(--ink);
  margin: 0 0 7px 0;
}
.ld-summary {
  font-size: 14.5px;
  line-height: 1.55;
  color: var(--text-2);
  max-width: 800px;
  margin: 0;
}
.ld-chips { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 12px; }
.ld-chip {
  font: 500 11.5px 'JetBrains Mono', monospace;
  color: var(--text-2);
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 6px;
  padding: 3px 9px;
}

/* Hero Card (Project Guide) */
.rs-hero {
  display: grid;
  grid-template-columns: minmax(0, 1.65fr) minmax(250px, 1fr);
  gap: 28px;
  align-items: center;
  background: var(--surface);
  border: 1px solid var(--line);
  border-top: 3px solid var(--accent);
  border-radius: 10px;
  padding: 28px 30px;
  margin: 2px 0 22px 0;
  box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
}
.rs-hero-title {
  font: 800 34px/1.12 'Plus Jakarta Sans', 'Inter', system-ui, sans-serif;
  letter-spacing: -0.035em;
  color: var(--ink);
  margin: 0 0 12px 0;
}
.rs-hero-lead {
  font-size: 15.5px;
  line-height: 1.6;
  color: var(--text-2);
  margin: 0;
  max-width: 640px;
}
.rs-fact-rail {
  background: var(--bg);
  border: 1px solid var(--line);
  border-radius: 8px;
  padding: 16px 18px;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 14px 16px;
}
.rs-fact-item {
  border-left: 2px solid var(--accent-border);
  padding-left: 10px;
}
.rs-fact-label {
  font: 500 10.5px 'JetBrains Mono', monospace;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: var(--muted);
}
.rs-fact-val {
  font: 700 16px/1.25 'Plus Jakarta Sans', system-ui, sans-serif;
  color: var(--ink);
  margin-top: 3px;
}

/* Section heading */
.rs-sec-head {
  margin: 22px 0 12px 0;
  padding-bottom: 7px;
  border-bottom: 1px solid var(--line);
}
.rs-sec-title {
  font: 700 15.5px/1.3 'Plus Jakarta Sans', 'Inter', system-ui, sans-serif;
  color: var(--ink);
  letter-spacing: -0.015em;
}
.rs-sec-sub {
  font-size: 13px;
  color: var(--muted);
  margin-top: 2px;
}

/* Workflow cards grid (Project Guide) */
.rs-flow-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 12px;
  margin: 12px 0 14px 0;
}
.rs-flow-item {
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 8px;
  padding: 14px 15px;
}
.rs-flow-num {
  display: inline-block;
  font: 600 11px 'JetBrains Mono', monospace;
  color: var(--accent);
  background: var(--accent-soft);
  border: 1px solid var(--accent-border);
  border-radius: 5px;
  padding: 1px 7px;
  margin-bottom: 7px;
}
.rs-flow-item strong {
  display: block;
  font: 600 13.5px/1.3 'Inter', sans-serif;
  color: var(--ink);
  margin-bottom: 3px;
}
.rs-flow-item span {
  display: block;
  font-size: 12.5px;
  line-height: 1.48;
  color: var(--muted);
}

/* Horizontal step tracker (Batch Risk Analysis) */
.rs-stepper {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 10px;
  margin: 6px 0 22px 0;
}
.rs-step {
  padding: 12px 15px;
  background: var(--band);
  border: 1px solid var(--line);
  border-radius: 8px;
}
.rs-step.active {
  background: var(--surface);
  border-color: var(--accent-border);
  border-left: 3px solid var(--accent);
}
.rs-step-k {
  font: 600 10.5px 'JetBrains Mono', monospace;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--accent);
}
.rs-step-v {
  font: 600 13.5px/1.3 'Inter', sans-serif;
  color: var(--ink);
  margin-top: 2px;
}

/* Elevated KPI Card Strip */
.rs-kpis {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
  gap: 12px;
  margin: 6px 0 22px 0;
}
.rs-kpi {
  background: var(--surface);
  border: 1px solid var(--line);
  border-top: 2px solid var(--tone, var(--accent));
  border-radius: 8px;
  padding: 14px 16px;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.025);
}
.rs-kpi-label {
  font: 500 11.5px 'Inter', sans-serif;
  color: var(--muted);
}
.rs-kpi-num {
  font: 700 25px/1.2 'Plus Jakarta Sans', 'Inter', system-ui, sans-serif;
  letter-spacing: -0.025em;
  color: var(--tone, var(--ink));
  margin-top: 4px;
}
.rs-kpi-sub {
  font: 400 11.5px 'Inter', sans-serif;
  color: var(--muted);
  margin-top: 3px;
}

/* Tooltip */
.ld-i {
  display: inline-flex; align-items: center; justify-content: center;
  width: 14px; height: 14px; margin-left: 5px; border-radius: 50%;
  border: 1px solid var(--line-strong); color: var(--muted);
  font: 600 9px 'Inter', sans-serif;
  cursor: help; position: relative; vertical-align: middle;
}
.ld-i:hover { border-color: var(--accent); color: var(--accent); }
.ld-i:hover::after {
  content: attr(data-def); position: absolute; left: 0; top: 1.8em; z-index: 90;
  background: var(--ink); color: #F8FAFC; font: 400 12px/1.45 'Inter', sans-serif;
  width: 260px; padding: 9px 11px; border-radius: 6px;
  white-space: normal; text-align: left;
  box-shadow: 0 8px 24px rgba(15, 23, 42, 0.22);
}

/* Verdict band — crisp card with 4px semantic left accent */
.ld-bl {
  background: var(--surface);
  border: 1px solid var(--line);
  border-left: 4px solid var(--rule, var(--accent));
  border-radius: 8px;
  padding: 16px 20px 14px;
  margin: 6px 0 20px;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.025);
}
.ld-bl-label {
  font: 600 10.5px 'JetBrains Mono', monospace;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--muted);
}
.ld-bl-q {
  font: 700 16px/1.35 'Plus Jakarta Sans', 'Inter', system-ui, sans-serif;
  margin: 3px 0 8px;
  color: var(--ink);
}
.ld-verdict {
  display: inline-block;
  font: 600 12px 'Inter', sans-serif;
  padding: 3px 10px;
  border-radius: 6px;
  margin-bottom: 8px;
  color: var(--tone);
  background: var(--soft-bg);
}
.ld-verdict.small {
  font-size: 11.5px;
  padding: 2px 8px;
  margin: 2px 0 0;
}
.ld-bl p {
  margin: 0 0 5px;
  font-size: 13.5px;
  line-height: 1.55;
  color: var(--text-2);
  max-width: 840px;
}
.ld-bl-foot {
  display: flex; flex-wrap: wrap; gap: 10px 30px;
  margin-top: 12px; padding-top: 10px;
  border-top: 1px solid var(--line);
}
.ld-bl-foot .lab {
  font: 500 10.5px 'JetBrains Mono', monospace;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: var(--muted);
  display: block;
  margin-bottom: 2px;
}
.ld-bl-foot .val { font-size: 13px; color: var(--ink); font-weight: 500; }

/* Card / section heading */
.ld-card-head { margin: 0 0 10px; }
.ld-card-title {
  font: 700 14.5px 'Plus Jakarta Sans', 'Inter', system-ui, sans-serif;
  color: var(--ink);
  letter-spacing: -0.01em;
}
.ld-takeaway {
  font-size: 12.5px;
  color: var(--muted);
  margin: 2px 0 0;
  line-height: 1.45;
}

/* Bordered panel container */
[data-testid="stVerticalBlockBorderWrapper"] {
  background: var(--surface) !important;
  border: 1px solid var(--line) !important;
  border-radius: 10px !important;
  padding: 16px 20px;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.025) !important;
  overflow: visible;
}

/* Elevated KPI card row (Overview & cohort panels) */
.ld-tiles {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
  gap: 12px;
  margin: 8px 0 20px;
}
.ld-tile {
  padding: 15px 17px;
  background: var(--surface);
  border: 1px solid var(--line);
  border-top: 2px solid var(--tone, var(--accent));
  border-radius: 8px;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.025);
}
.ld-tile .lab {
  font: 500 11.5px 'Inter', sans-serif;
  color: var(--muted);
}
.ld-tile .num {
  font: 700 24px/1.2 'Plus Jakarta Sans', 'Inter', system-ui, sans-serif;
  margin-top: 4px;
  color: var(--tone, var(--ink));
  letter-spacing: -0.025em;
}
.ld-tile .sub {
  font: 400 11.5px 'Inter', sans-serif;
  color: var(--muted);
  margin-top: 3px;
}
.ld-tiles.small .num { font-size: 19px; }
.ld-tiles.stack { grid-template-columns: 1fr; gap: 8px; }
.ld-tiles.four { grid-template-columns: repeat(4, minmax(0, 1fr)); }
.ld-tiles.five { grid-template-columns: repeat(5, minmax(0, 1fr)); }

/* Empty state panel */
.rs-empty {
  background: var(--surface);
  border: 1px dashed var(--line-strong);
  border-radius: 10px;
  padding: 34px 28px;
  text-align: left;
  margin-top: 8px;
}
.rs-empty-title {
  font: 700 15.5px 'Plus Jakarta Sans', 'Inter', sans-serif;
  color: var(--ink);
  margin-bottom: 6px;
}
.rs-empty p {
  font-size: 13.5px;
  color: var(--muted);
  margin: 0 0 10px 0;
  max-width: 460px;
}
.rs-empty ul {
  margin: 8px 0 0 18px;
  padding: 0;
  font-size: 13px;
  color: var(--text-2);
}

/* Source strip */
.ld-source {
  font-size: 12.5px;
  color: var(--text-2);
  background: var(--accent-soft);
  border: 1px solid var(--accent-border);
  border-left: 3px solid var(--accent);
  border-radius: 6px;
  padding: 9px 13px;
  margin: 4px 0 18px;
}
.ld-source.warn {
  background: #FFFBEB;
  border-color: #FDE68A;
  border-left-color: var(--amber);
  color: #78350F;
}

.ld-side-title {
  font: 600 10.5px 'JetBrains Mono', monospace;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--muted);
  margin: 8px 0 6px;
}

/* Buttons */
.stButton > button[kind="primary"],
.stDownloadButton > button[kind="primary"] {
  background: var(--accent);
  border-color: var(--accent);
  color: #FFFFFF !important;
  font-weight: 600;
  border-radius: 7px;
  padding: 0.48rem 1.2rem;
}
.stButton > button[kind="primary"] p,
.stButton > button[kind="primary"] span,
.stDownloadButton > button[kind="primary"] p,
.stDownloadButton > button[kind="primary"] span {
  color: #FFFFFF !important;
}
.stButton > button[kind="primary"]:hover,
.stDownloadButton > button[kind="primary"]:hover {
  background: var(--accent-hover);
  border-color: var(--accent-hover);
  color: #FFFFFF !important;
}
.stButton > button[kind="secondary"],
.stDownloadButton > button {
  background: var(--surface);
  border-color: var(--line-strong);
  color: var(--ink);
  border-radius: 7px;
  font-weight: 500;
}
.stButton > button[kind="secondary"]:hover,
.stDownloadButton > button:hover {
  border-color: var(--accent);
  color: var(--accent);
  background: var(--accent-soft);
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
  gap: 20px;
  border-bottom: 1px solid var(--line);
  margin-bottom: 16px;
}
.stTabs [data-baseweb="tab"] {
  padding: 8px 2px 10px 2px;
  font-family: 'Inter', sans-serif;
  font-size: 13.5px;
  font-weight: 500;
  color: var(--muted);
}
.stTabs [aria-selected="true"] { color: var(--accent); font-weight: 600; }
.stTabs [data-baseweb="tab-highlight"] { background-color: var(--accent); height: 2px; }

/* Tables, inputs & expanders */
[data-testid="stDataFrame"] {
  border: 1px solid var(--line);
  border-radius: 8px;
  overflow: hidden;
  background: var(--surface);
}
[data-testid="stExpander"] {
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 8px;
}
[data-testid="stFileUploader"] section {
  background: var(--surface);
  border: 1px dashed var(--line-strong);
  border-radius: 8px;
}

.stMarkdown table {
  border-collapse: collapse;
  width: 100%;
  margin: 10px 0 18px;
  font-size: 13.5px;
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 8px;
  overflow: hidden;
}
.stMarkdown th {
  text-align: left;
  color: var(--ink);
  background: var(--band);
  font-weight: 600;
  border-bottom: 1px solid var(--line);
  padding: 9px 12px;
}
.stMarkdown td {
  color: var(--text-2);
  border-bottom: 1px solid var(--line);
  padding: 9px 12px;
  vertical-align: top;
}
.stMarkdown tr:last-child td { border-bottom: none; }

.js-plotly-plot, .plot-container { max-width: 100% !important; }
.ov-head { min-height: 3.6em; }
.ov-foot { font-size: 12px; color: var(--muted); margin: 16px 0 0; }
[data-testid="stSelectbox"] label p { font-size: 12px; font-weight: 500; color: var(--muted); }

hr { border-color: var(--line) !important; margin: 1.4rem 0 !important; }

.author-foot {
  margin-top: 40px;
  padding-top: 16px;
  border-top: 1px solid var(--line);
  font: 400 12px/1.6 'Inter', system-ui, sans-serif;
  color: var(--muted);
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 8px;
}

/* ---- Responsive ---- */
@media (max-width: 1024px) {
  .rs-hero { grid-template-columns: 1fr; gap: 20px; }
  .rs-flow-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .ld-tiles.five, .ld-tiles.four { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .ov-head { min-height: 0; }
}
@media (max-width: 720px) {
  .block-container,
  [data-testid="stMainBlockContainer"] {
    padding-top: 2.4rem !important;
    padding-left: 1rem !important;
    padding-right: 1rem !important;
  }
  .rs-topbar { flex-wrap: wrap; gap: 8px; padding: 10px 12px; }
  .rs-topbar-tag { display: none; }
  .rs-hero { padding: 20px 18px; }
  .rs-hero-title { font-size: 26px; }
  .rs-fact-rail { grid-template-columns: 1fr; }
  .ld-headline { font-size: 22px; }
  .rs-flow-grid { grid-template-columns: 1fr; }
  .rs-stepper { grid-template-columns: 1fr; }
  .rs-kpis { grid-template-columns: 1fr 1fr; }
  .ld-tiles.five, .ld-tiles.four { grid-template-columns: 1fr 1fr; }
  .stMarkdown table {
    display: block;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
    max-width: 100%;
  }
  .stMarkdown td, .stMarkdown th {
    padding: 7px 9px;
    font-size: 12.5px;
    overflow-wrap: anywhere;
  }
  div[class*="st-key-rs_page"] [role="radiogroup"] label { padding: 6px 9px !important; }
}
</style>
"""


def brand_mark() -> str:
    """Return RouteShield top-bar brand lockup with geometric shield SVG logo."""
    svg = _load_logo_svg()
    return (
        '<div class="rs-topbar">'
        '<div class="rs-topbar-left">'
        f'<div class="rs-topbar-logo">{svg}</div>'
        '<div class="rs-topbar-brand">'
        '<span class="rs-topbar-name">RouteShield</span>'
        '<span class="rs-topbar-tag">Intelligent Delivery Risk Analytics</span>'
        "</div></div>"
        '<div class="rs-topbar-meta">'
        '<span class="rs-status-pill">DataCo · 65,752 orders</span>'
        "</div></div>"
    )


def info(text: str) -> str:
    """Return a small circled i that shows text on hover."""
    return f'<span class="ld-i" data-def="{_e(text)}">i</span>'


def chip(label: str, tip: str | None = None) -> str:
    """Return one subtle mono chip, with an optional hover tooltip."""
    tip_html = info(tip) if tip else ""
    return f'<span class="ld-chip">{_e(label)}{tip_html}</span>'


def header(
    eyebrow: str,
    headline: str,
    summary: str,
    chips: Sequence[tuple[str, str | None]] = (),
) -> str:
    """Return the page header."""
    chips_html = "".join(chip(label, tip) for label, tip in chips)
    chips_block = f'<div class="ld-chips">{chips_html}</div>' if chips_html else ""
    eyebrow_block = f'<div class="ld-eyebrow">{_e(eyebrow)}</div>' if eyebrow else ""
    return (
        '<div class="ld-header">'
        f"{eyebrow_block}"
        f'<div class="ld-headline">{_e(headline)}</div>'
        f'<p class="ld-summary">{_e(summary)}</p>'
        f"{chips_block}</div>"
    )


def section_title(title: str, subtitle: str | None = None) -> str:
    """Return a hairline-ruled section heading."""
    sub = f'<div class="rs-sec-sub">{_e(subtitle)}</div>' if subtitle else ""
    return (
        '<div class="rs-sec-head">'
        f'<div class="rs-sec-title">{_e(title)}</div>{sub}</div>'
    )


def kpi_strip(items: Sequence[tuple[str, str, str | None, str]]) -> str:
    """Render an elevated KPI card strip: (label, value, sub, tone)."""
    parts: list[str] = []
    for label, value, sub, tone in items:
        color = (
            tone_colors(tone)[0] if tone in ("problem", "caution", "good") else ACCENT
        )
        num_color = (
            tone_colors(tone)[0] if tone in ("problem", "caution", "good") else INK
        )
        sub_html = f'<div class="rs-kpi-sub">{_e(sub)}</div>' if sub else ""
        parts.append(
            f'<div class="rs-kpi" style="--tone:{color}">'
            f'<div class="rs-kpi-label">{_e(label)}</div>'
            f'<div class="rs-kpi-num" style="color:{num_color}">{_e(value)}</div>'
            f"{sub_html}</div>"
        )
    return f'<div class="rs-kpis">{"".join(parts)}</div>'


def workflow_grid(steps: Sequence[tuple[str, str, str]]) -> str:
    """Render a responsive horizontal workflow card grid: (number, title, body)."""
    items = "".join(
        f'<div class="rs-flow-item">'
        f'<div class="rs-flow-num">{_e(num)}</div>'
        f"<strong>{_e(title)}</strong>"
        f"<span>{_e(desc)}</span></div>"
        for num, title, desc in steps
    )
    return f'<div class="rs-flow-grid">{items}</div>'


def step_tracker(steps: Sequence[tuple[str, str, bool]]) -> str:
    """Render a 3-step horizontal workflow bar: (step_label, title, active)."""
    items = "".join(
        f'<div class="rs-step{" active" if active else ""}">'
        f'<div class="rs-step-k">{_e(k)}</div>'
        f'<div class="rs-step-v">{_e(v)}</div></div>'
        for k, v, active in steps
    )
    return f'<div class="rs-stepper">{items}</div>'


def empty_state(title: str, body: str, bullets: Sequence[str] = ()) -> str:
    """Render a clean dashed empty-state panel."""
    li_html = "".join(f"<li>{_e(b)}</li>" for b in bullets)
    ul_block = f"<ul>{li_html}</ul>" if li_html else ""
    return (
        '<div class="rs-empty">'
        f'<div class="rs-empty-title">{_e(title)}</div>'
        f"<p>{_e(body)}</p>{ul_block}</div>"
    )


def bottom_line(
    question: str,
    answer: str,
    tone: str,
    sentences: Sequence[str],
    act: str | None = None,
    confidence: str | None = None,
    confidence_why: str | None = None,
    would_change: str | None = None,
) -> str:
    """Return a verdict card with a crisp 4px semantic left accent."""
    text, soft, _ = tone_colors(tone)
    paragraphs = "".join(f"<p>{_e(s)}</p>" for s in sentences)
    foot_parts: list[str] = []
    if act:
        foot_parts.append(
            f'<div class="act"><span class="lab">Recommended action</span>'
            f'<span class="val">{_e(act)}</span></div>'
        )
    if confidence:
        why = info(confidence_why) if confidence_why else ""
        foot_parts.append(
            f'<div><span class="lab">Confidence</span>'
            f'<span class="val">{_e(confidence)}{why}</span></div>'
        )
    if would_change:
        foot_parts.append(
            f'<div><span class="lab">What would change this</span>'
            f'<span class="val">{_e(would_change)}</span></div>'
        )
    foot = f'<div class="ld-bl-foot">{"".join(foot_parts)}</div>' if foot_parts else ""
    return (
        f'<div class="ld-bl" style="--rule:{text}">'
        '<div class="ld-bl-label">Summary</div>'
        f'<div class="ld-bl-q">{_e(question)}</div>'
        f'<div class="ld-verdict" style="--tone:{text};--soft-bg:{soft}">{_e(answer)}</div>'
        f"{paragraphs}{foot}</div>"
    )


def card_heading(
    title: str, takeaway: str | None = None, tip: str | None = None
) -> str:
    """Return a clean section/chart heading with optional takeaway and tooltip."""
    tip_html = info(tip) if tip else ""
    take = f'<div class="ld-takeaway">{_e(takeaway)}</div>' if takeaway else ""
    return (
        '<div class="ld-card-head">'
        f'<div class="ld-card-title">{_e(title)}{tip_html}</div>{take}</div>'
    )


def tile(
    label: str,
    value: str,
    tone: str = "neutral",
    sub: str | None = None,
    tip: str | None = None,
) -> str:
    """Return one elevated stat card; neutral values stay primary ink."""
    border_color = (
        tone_colors(tone)[0] if tone in ("problem", "caution", "good") else ACCENT
    )
    num_color = tone_colors(tone)[0] if tone in ("problem", "caution", "good") else INK
    sub_html = f'<div class="sub">{_e(sub)}</div>' if sub else ""
    tip_html = info(tip) if tip else ""
    return (
        f'<div class="ld-tile" style="--tone:{border_color}">'
        f'<div class="lab">{_e(label)}{tip_html}</div>'
        f'<div class="num" style="color:{num_color}">{_e(value)}</div>{sub_html}</div>'
    )


def tiles(items: Sequence[str], variant: str = "") -> str:
    """Wrap stat cards in a responsive grid row."""
    return f'<div class="ld-tiles {_e(variant)}">{"".join(items)}</div>'


def tag(text: str, tone: str = "neutral") -> str:
    """Return a small semantic status label."""
    color, soft, _ = tone_colors(tone)
    return (
        f'<span class="ld-verdict small" style="--tone:{color};--soft-bg:{soft}">'
        f"{_e(text)}</span>"
    )


def source_note(text: str, warn: bool = False) -> str:
    """Return a left-accented data-source note."""
    cls = "ld-source warn" if warn else "ld-source"
    return f'<div class="{cls}">{_e(text)}</div>'


def side_title(text: str) -> str:
    """Return a quiet monospace section label."""
    return f'<div class="ld-side-title">{_e(text)}</div>'


# ---------------------------------------------------------------------------
# Plotly
# ---------------------------------------------------------------------------
def plotly_layout(**overrides: Any) -> dict[str, Any]:
    """Return shared RouteShield Plotly layout settings."""
    base: dict[str, Any] = {
        "paper_bgcolor": "rgba(0,0,0,0)",
        "plot_bgcolor": "rgba(0,0,0,0)",
        "font": {"family": FONT_BODY, "color": INK, "size": 12},
        "title": {"text": None},
        "hoverlabel": {
            "bgcolor": "#FFFFFF",
            "bordercolor": CARD_BORDER,
            "font": {"family": FONT_BODY, "color": INK, "size": 12},
        },
        "xaxis": {
            "gridcolor": GRID,
            "zeroline": False,
            "linecolor": CARD_BORDER,
            "title": {"font": {"color": SLATE, "size": 12}},
            "tickfont": {"color": SLATE},
        },
        "yaxis": {
            "gridcolor": GRID,
            "zeroline": False,
            "linecolor": CARD_BORDER,
            "title": {"font": {"color": SLATE, "size": 12}},
            "tickfont": {"color": SLATE},
        },
    }
    base.update(overrides)
    return base


def style_figure(fig: go.Figure) -> go.Figure:
    """Apply the shared RouteShield layout without modifying margins."""
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"family": FONT_BODY, "color": INK},
        hoverlabel={
            "bgcolor": "#FFFFFF",
            "bordercolor": CARD_BORDER,
            "font": {"family": FONT_BODY, "color": INK, "size": 12},
        },
    )
    fig.update_xaxes(gridcolor=GRID, linecolor=CARD_BORDER, tickfont={"color": SLATE})
    fig.update_yaxes(gridcolor=GRID, linecolor=CARD_BORDER, tickfont={"color": SLATE})
    return fig


# ---------------------------------------------------------------------------
# Streamlit helpers
# ---------------------------------------------------------------------------
def inject_css() -> None:
    """Inject fonts and the stylesheet once per run."""
    st.markdown(CSS, unsafe_allow_html=True)


def author_footer(note: str = "") -> str:
    """Footer with RouteShield label and optional context note."""
    tail = f" · {note}" if note else ""
    return f'<div class="author-foot">RouteShield{tail}</div>'


def render(html: str) -> None:
    """Render a builder's HTML string."""
    st.markdown(html, unsafe_allow_html=True)


@contextmanager
def card(
    title: str, takeaway: str | None = None, tip: str | None = None
) -> Iterator[None]:
    """Elevated hairline-bordered panel with a clean heading and optional takeaway."""
    with st.container(border=True):
        render(card_heading(title, takeaway, tip))
        yield
