#!/usr/bin/env python3
"""
Refinery Pinch · CHP · Basis Reconciliation · Gas Plant J-T — Integrated Simulator

Author:  Dr. Amjad A Shah, BSc, MSc, MPhil, PhD, FHEA, SPE, MEI, CEng
Contact: petromentor1@gmail.com

Run:  streamlit run main.py
"""
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Pinch · CHP · Basis · J-T Simulator — Dr. Amjad A Shah",
    layout="wide",
    initial_sidebar_state="collapsed",
)

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Refinery Pinch · CHP · Basis · J-T — Dr. Amjad A Shah</title>
<style>
  * { box-sizing: border-box; }
  html, body { margin: 0; padding: 0; }
  body { font-family: 'Segoe UI', Tahoma, sans-serif; background: #f4f6f9; color: #222; }

  header { background: linear-gradient(135deg,#1a3a5c 0%,#2c5282 100%); color: #fff; padding: 16px 26px; }
  header h1 { margin: 0; font-size: 21px; letter-spacing: -0.3px; }
  header p { margin: 6px 0 0; font-size: 12.5px; opacity: 0.9; max-width: 1000px; }
  header .signature {
    font-size: 13px; font-weight: 700; color: #f6ad55;
    margin: 8px 0 6px; letter-spacing: 0.3px;
  }
  header .signature a {
    color: #f6ad55; text-decoration: none;
    border-bottom: 1px dotted #f6ad55;
  }
  header .signature a:hover {
    color: #fff; border-bottom-color: #fff;
  }

  .top-nav { display: flex; background: #0f2438; flex-wrap: wrap; }
  .top-nav button {
    flex: 1; background: #0f2438; color: #a8bdd4;
    border: none; padding: 14px 10px; cursor: pointer;
    font-size: 13.5px; font-weight: 600; letter-spacing: 0.2px;
    border-bottom: 4px solid transparent; transition: all 0.2s;
    display: flex; align-items: center; justify-content: center; gap: 8px;
    min-width: 150px;
  }
  .top-nav button:hover { background: #16324a; color: #d6e4f0; }
  .top-nav button.active {
    background: #f4f6f9; color: #1a3a5c;
    border-bottom-color: #f6ad55;
  }
  .top-nav button .badge {
    font-size: 10px; background: #f6ad55; color: #1a3a5c;
    padding: 1px 6px; border-radius: 8px; font-weight: 700;
  }

  .sub-nav { display: flex; flex-wrap: wrap; background: #2c5282; padding: 0; }
  .sub-nav[data-active="false"] { display: none; }
  .sub-nav button {
    flex: 1 0 auto; background: #2c5282; color: #d6e4f0;
    border: none; padding: 10px 8px; cursor: pointer; font-size: 12px;
    border-bottom: 3px solid transparent; transition: all 0.15s;
  }
  .sub-nav button:hover { background: #365f92; }
  .sub-nav button.active {
    background: #fff; color: #1a3a5c;
    border-bottom-color: #f6ad55; font-weight: 600;
  }

  main { padding: 18px 26px 40px; }
  .panel { display: none; }
  .panel.active { display: block; }

  .card {
    background: #fff; border-radius: 8px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.08);
    padding: 18px; margin-bottom: 16px;
    border-left: 4px solid #2c5282;
  }
  .card h2 { margin: 0 0 6px; font-size: 16px; color: #1a3a5c; }
  .card .sub { font-size: 12px; color: #555; margin: 0 0 12px; font-style: italic; }

  .row { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-bottom: 10px; }
  .row.three { grid-template-columns: 1fr 1fr 1fr; }
  .field label {
    display: block; font-size: 12px; color: #444;
    margin-bottom: 4px; font-weight: 600;
  }
  .field input[type=number], .field select {
    width: 100%; padding: 7px 9px;
    border: 1px solid #cbd5e0; border-radius: 5px;
    font-size: 13px; background: #fff; font-family: inherit;
  }
  .field input:focus, .field select:focus {
    outline: none; border-color: #2c5282;
    box-shadow: 0 0 0 3px rgba(44,82,130,0.15);
  }

  .slider-wrap {
    background: #f7fafc; border: 1px solid #e2e8f0;
    border-radius: 6px; padding: 12px; margin: 8px 0;
  }
  .slider-header {
    display: flex; justify-content: space-between; align-items: center;
    margin-bottom: 8px;
  }
  .slider-label { font-size: 12.5px; font-weight: 600; color: #1a3a5c; }
  .slider-value {
    font-family: Consolas, monospace; font-size: 13px; font-weight: 700;
    background: #2c5282; color: #fff; padding: 2px 9px; border-radius: 12px;
    min-width: 70px; text-align: center;
  }
  input[type=range] {
    width: 100%; height: 6px; border-radius: 3px;
    background: linear-gradient(90deg,#bee3f8,#2c5282);
    -webkit-appearance: none; appearance: none;
    accent-color: #2c5282; cursor: pointer;
  }
  input[type=range]::-webkit-slider-thumb {
    -webkit-appearance: none; appearance: none;
    width: 20px; height: 20px; border-radius: 50%;
    background: #fff; border: 3px solid #2c5282;
    cursor: pointer; box-shadow: 0 2px 4px rgba(0,0,0,0.2);
  }
  input[type=range]::-moz-range-thumb {
    width: 20px; height: 20px; border-radius: 50%;
    background: #fff; border: 3px solid #2c5282;
    cursor: pointer; box-shadow: 0 2px 4px rgba(0,0,0,0.2);
  }

  .switch-row {
    display: flex; align-items: center; justify-content: space-between;
    padding: 10px 12px; background: #f7fafc;
    border: 1px solid #e2e8f0; border-radius: 6px;
    margin-bottom: 8px;
  }
  .switch-row .switch-info { flex: 1; padding-right: 12px; }
  .switch-row .switch-title { font-size: 12.5px; font-weight: 600; color: #1a3a5c; }
  .switch-row .switch-desc { font-size: 11px; color: #666; margin-top: 2px; }
  .switch {
    position: relative; display: inline-block;
    width: 52px; height: 28px; flex-shrink: 0;
    cursor: pointer;
  }
  .switch input { opacity: 0; width: 0; height: 0; }
  .switch-track {
    position: absolute; inset: 0;
    background: #cbd5e0; border-radius: 28px;
    transition: background 0.3s;
  }
  .switch-track::before {
    content: ""; position: absolute;
    width: 22px; height: 22px; left: 3px; top: 3px;
    background: #fff; border-radius: 50%;
    transition: transform 0.3s;
    box-shadow: 0 1px 3px rgba(0,0,0,0.25);
  }
  .switch input:checked + .switch-track { background: #38a169; }
  .switch input:checked + .switch-track::before { transform: translateX(24px); }

  .segmented {
    display: flex; border: 1px solid #cbd5e0; border-radius: 6px;
    overflow: hidden; background: #fff;
  }
  .segmented label {
    flex: 1; text-align: center; padding: 8px 6px;
    cursor: pointer; font-size: 12px; font-weight: 500;
    color: #555; background: #f7fafc;
    transition: all 0.15s; user-select: none;
    border-right: 1px solid #e2e8f0;
  }
  .segmented label:last-child { border-right: none; }
  .segmented input { display: none; }
  .segmented input:checked + label {
    background: #2c5282; color: #fff; font-weight: 600;
  }

  .output {
    background: #f0f7ff; border-radius: 6px; padding: 12px 14px;
    margin-top: 12px; border-left: 4px solid #3182ce;
  }
  .output .line {
    display: flex; justify-content: space-between;
    padding: 3px 0; font-size: 12.5px;
    border-bottom: 1px dashed #cbd5e0;
  }
  .output .line:last-child { border-bottom: none; }
  .output .label { color: #444; }
  .output .value { font-family: Consolas, monospace; font-weight: 600; color: #1a3a5c; }

  .verdict {
    padding: 10px 14px; border-radius: 6px; margin-top: 10px;
    font-size: 12.5px; font-weight: 600;
  }
  .verdict.ok { background: #c6f6d5; color: #22543d; }
  .verdict.warn { background: #feebc8; color: #7b341e; }
  .verdict.bad { background: #fed7d7; color: #742a2a; }

  .formula {
    font-family: Consolas, monospace; background: #edf2f7;
    padding: 8px 12px; border-radius: 5px; font-size: 11.5px;
    color: #2d3748; margin: 8px 0; overflow-x: auto;
    white-space: pre; line-height: 1.5;
  }
  .note {
    font-size: 12px; color: #666; line-height: 1.55; margin-top: 10px;
    background: #fafbfc; padding: 10px 12px; border-radius: 5px;
    border-left: 3px solid #a0aec0;
  }
  .note strong { color: #1a3a5c; }

  table.stream, table.pta {
    width: 100%; border-collapse: collapse; font-size: 11.5px; margin-top: 6px;
  }
  table.stream th, table.stream td,
  table.pta th, table.pta td {
    padding: 4px 6px; border-bottom: 1px solid #e2e8f0; text-align: left;
  }
  table.stream th, table.pta th {
    background: #edf2f7; font-weight: 600; color: #2d3748;
    font-size: 10.5px; text-transform: uppercase; letter-spacing: 0.3px;
  }
  table.stream input {
    width: 100%; border: 1px solid transparent; background: transparent;
    padding: 3px 4px; font-size: 11.5px; border-radius: 3px; font-family: inherit;
  }
  table.stream input:hover { border-color: #cbd5e0; }
  table.stream input:focus {
    outline: none; border-color: #2c5282; background: #fff;
  }
  table.stream tr.hot-row td:first-child { border-left: 3px solid #c53030; }
  table.stream tr.cold-row td:first-child { border-left: 3px solid #2b6cb0; }
  .pta-pinch td { background: #fff3cd !important; font-weight: 600; color: #7b341e; }

  .key-tile {
    background: #fff; border-radius: 8px; padding: 12px;
    text-align: center; border: 1px solid #e2e8f0;
    transition: all 0.2s;
  }
  .key-tile.highlight { border-color: #f6ad55; background: #fffaf0; }
  .key-tile.good { border-color: #38a169; background: #f0fff4; }
  .key-tile.warn { border-color: #ed8936; background: #fffaf0; }
  .key-tile.bad { border-color: #e53e3e; background: #fff5f5; }
  .key-num {
    font-size: 22px; font-weight: 700; color: #1a3a5c;
    font-family: Consolas, monospace; line-height: 1.2;
  }
  .key-lbl {
    font-size: 10.5px; text-transform: uppercase; letter-spacing: 0.5px;
    color: #666; margin-top: 3px;
  }

  .chart-svg { width: 100%; max-width: 760px; display: block; margin: 6px auto; }
  .bar-chart { width: 100%; margin: 10px 0; }
  .bar-chart svg { width: 100%; display: block; }

  .case-highlight {
    background: linear-gradient(135deg,#fffaf0 0%,#fef9ef 100%);
    border: 2px solid #f6ad55; border-radius: 8px;
    padding: 14px; margin-bottom: 14px;
  }
  .case-highlight h3 { margin: 0 0 8px; color: #c05621; font-size: 14px; }
  .case-highlight p { margin: 4px 0; font-size: 12.5px; line-height: 1.55; }

  .scenario-btn {
    background: #e2e8f0; border: none; padding: 8px 13px;
    border-radius: 6px; cursor: pointer; font-size: 12px;
    margin: 3px; font-weight: 600; color: #2d3748;
    transition: all 0.15s;
  }
  .scenario-btn:hover { background: #cbd5e0; }
  .scenario-btn.active { background: #2c5282; color: #fff; }

  .limit-card {
    border-left: 4px solid #e53e3e; background: #fff5f5;
    padding: 12px; border-radius: 6px; margin-bottom: 10px;
  }
  .limit-card.medium { border-left-color: #ed8936; background: #fffaf0; }
  .limit-card.ok { border-left-color: #38a169; background: #f0fff4; }
  .limit-card h3 { margin: 0 0 6px; font-size: 13px; color: #1a3a5c; }
  .limit-card p { margin: 4px 0; font-size: 12px; }
  .limit-metric { font-family: Consolas, monospace; font-weight: 700; }

  .dash-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 14px; }
  .dash-card {
    background: #fff; border-radius: 10px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    padding: 18px; border-top: 4px solid #2c5282;
    transition: transform 0.15s, box-shadow 0.15s;
    cursor: pointer;
  }
  .dash-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 14px rgba(0,0,0,0.12);
  }
  .dash-card h3 { margin: 0 0 10px; font-size: 15px; color: #1a3a5c; display: flex; align-items: center; gap: 8px; }
  .dash-card .kpi { font-size: 24px; font-weight: 700; font-family: Consolas, monospace; color: #2c5282; }
  .dash-card .kpi-label { font-size: 11px; text-transform: uppercase; color: #666; margin-bottom: 4px; letter-spacing: 0.5px; }
  .dash-card .row-kpi { display: flex; justify-content: space-between; padding: 4px 0; font-size: 12px; border-bottom: 1px dashed #e2e8f0; }
  .dash-card .row-kpi:last-child { border-bottom: none; }
  .dash-card .row-kpi .v { font-family: Consolas, monospace; font-weight: 600; color: #1a3a5c; }

  .crosslink-banner {
    background: linear-gradient(90deg, #ebf8ff, #f0fff4);
    border: 1px solid #90cdf4; border-radius: 8px;
    padding: 12px 16px; margin-bottom: 14px;
    display: flex; align-items: center; gap: 12px;
  }
  .crosslink-banner .arrow { font-size: 22px; color: #38a169; font-weight: 700; }
  .crosslink-banner .text { flex: 1; font-size: 12.5px; color: #2c5282; }

  /* CONTINUOUS ANIMATIONS */
  @keyframes flowDashMove {
    from { stroke-dashoffset: 28; }
    to { stroke-dashoffset: 0; }
  }
  .flow-dash {
    stroke-dasharray: 7 7;
    animation: flowDashMove 0.75s linear infinite;
  }

  @keyframes spinImpellerCSS {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
  }
  .impeller-spin {
    transform-box: fill-box;
    transform-origin: center;
    animation: spinImpellerCSS 0.85s linear infinite;
  }

  @keyframes vibration {
    0%, 100% { transform: translate(0, 0); }
    20% { transform: translate(1px, -0.8px); }
    40% { transform: translate(-1px, 0.8px); }
    60% { transform: translate(0.8px, 0.5px); }
    80% { transform: translate(-0.8px, -0.5px); }
  }
  .comp-vibrate {
    animation: vibration 0.12s linear infinite;
  }

  @keyframes liquidSlosh {
    0%, 100% { transform: translateX(0px); }
    50% { transform: translateX(3px); }
  }
  .liq-slosh {
    animation: liquidSlosh 2.0s ease-in-out infinite;
  }

  @keyframes coldPulse {
    0%, 100% { stroke-opacity: 1; fill-opacity: 0.25; }
    50% { stroke-opacity: 0.35; fill-opacity: 0.08; }
  }
  .cold-pulse {
    animation: coldPulse 1.4s ease-in-out infinite;
  }

  @keyframes sparkFade {
    0% { opacity: 0.95; transform: scale(1); }
    100% { opacity: 0; transform: scale(0.2); }
  }
  .erosion-spark {
    animation: sparkFade 0.55s ease-out infinite;
    transform-box: fill-box;
    transform-origin: center;
  }

  footer {
    text-align: center; padding: 18px 16px; font-size: 11px;
    color: #666; background: #edf2f7; margin-top: 20px;
    line-height: 1.7;
  }
  footer .signature {
    font-size: 12.5px; font-weight: 700; color: #1a3a5c;
    letter-spacing: 0.3px; margin-bottom: 4px;
  }
  footer .signature a {
    color: #2c5282; text-decoration: none;
    border-bottom: 1px dotted #2c5282;
  }
  footer .signature a:hover { color: #1a3a5c; }
  footer .credit {
    font-size: 11px; color: #888;
  }

  @media (max-width: 720px) {
    .top-nav button { font-size: 12px; padding: 10px 4px; min-width: 110px; }
    .row, .row.three { grid-template-columns: 1fr; }
    main { padding: 12px; }
    header .signature { font-size: 11.5px; }
  }
</style>
</head>
<body>

<header>
  <h1>🏭 Refinery Pinch · CHP · Basis · J-T — Integrated Simulator</h1>
  <p class="signature">
    Dr. Amjad A Shah, BSc, MSc, MPhil, PhD, FHEA, SPE, MEI, CEng
    &nbsp;·&nbsp;
    <a href="mailto:petromentor1@gmail.com">petromentor1@gmail.com</a>
  </p>
  <p>Four teaching simulators combined: Pinch Analysis, CHP, Basis Reconciliation, and Gas Plant J-T &amp; Impeller Erosion. Live cross-links propagate corrected fuel energy between modules.</p>
</header>

<!-- TOP NAV: Dashboard → Basis Reconciliation → CHP Analysis → Gas Plant J-T → Pinch -->
<nav class="top-nav" id="top-nav">
  <button data-section="dashboard" class="active">🎯 Dashboard</button>
  <button data-section="basis">🧮 Basis Reconciliation <span class="badge">6</span></button>
  <button data-section="chp">⚡ CHP Analysis <span class="badge">5</span></button>
  <button data-section="jt">🛢️ Gas Plant J-T <span class="badge">1</span></button>
  <button data-section="pinch">🔥 Pinch Analysis <span class="badge">6</span></button>
</nav>

<nav class="sub-nav" id="sub-pinch" data-active="false">
  <button data-tab="pinch-streams" class="active">Streams &amp; Targeting</button>
  <button data-tab="pinch-pta">Problem Table</button>
  <button data-tab="pinch-composite">Composite</button>
  <button data-tab="pinch-gcc">GCC</button>
  <button data-tab="pinch-violations">Violations</button>
  <button data-tab="pinch-scenarios">Scenarios</button>
</nav>

<nav class="sub-nav" id="sub-chp" data-active="false">
  <button data-tab="chp-efficiency" class="active">Efficiency &amp; PES</button>
  <button data-tab="chp-heat">Heat Demand</button>
  <button data-tab="chp-economics">Economics</button>
  <button data-tab="chp-limits">Limitations</button>
  <button data-tab="chp-scenarios">Scenarios</button>
</nav>

<nav class="sub-nav" id="sub-basis" data-active="false">
  <button data-tab="basis-fuel" class="active">Fuel Gas</button>
  <button data-tab="basis-meter">Meter Correction</button>
  <button data-tab="basis-combustion">Combustion Air</button>
  <button data-tab="basis-compressor">Compressor k</button>
  <button data-tab="basis-letdown">Pressure Letdown</button>
  <button data-tab="basis-summary">Combined Summary</button>
</nav>

<main>

<!-- GAS PLANT J-T & IMPELLER EROSION PANEL -->
<section id="jt-main" class="panel">
  <div class="case-highlight">
    <h3>Hidden Margin Trap — Gas Plant Inlet Separator &amp; Impeller Erosion</h3>
    <p><strong>Normal-looking control room:</strong> Separator temperature controller holds steady at <strong>30 °C</strong>, well below the upstream <strong>38 °C</strong> dew point at 60 bar.</p>
    <p><strong>What happens across the valve:</strong> A <strong>25 bar</strong> pressure drop across the J-T regulator cools the gas by <strong>10 °C</strong> (entering at 35 °C vs. a 30 °C dew point at 35 bar)—leaving only a <strong>5 °C</strong> safety margin.</p>
    <p><strong>Failure cascade:</strong> A colder night or heavier gas well pushes the stream below its dew point. The undersized mesh pad floods, carrying liquid droplets into the compressor suction and eroding the impeller over months.</p>
  </div>

  <div class="card">
    <h2>Live Process Flow &amp; Impeller Health Schematic</h2>
    <svg id="jt-svg" viewBox="0 0 860 280" style="width:100%; max-width:860px; display:block; margin:0 auto; background:#f8fafc; border-radius:8px; border:1px solid #e2e8f0;">
      <defs>
        <linearGradient id="pipeHotGrad" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stop-color="#cbd5e0"/>
          <stop offset="100%" stop-color="#a0aec0"/>
        </linearGradient>
        <linearGradient id="pipeColdGrad" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stop-color="#90cdf4"/>
          <stop offset="100%" stop-color="#63b3ed"/>
        </linearGradient>
        <linearGradient id="vesselGrad" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stop-color="#edf2f7"/>
          <stop offset="50%" stop-color="#ffffff"/>
          <stop offset="100%" stop-color="#e2e8f0"/>
        </linearGradient>
      </defs>

      <!-- Upstream Pipe -->
      <rect x="20" y="110" width="150" height="32" fill="url(#pipeHotGrad)" rx="4" stroke="#718096" stroke-width="1.2"/>
      <line x1="22" y1="126" x2="168" y2="126" stroke="#e53e3e" stroke-width="3" class="flow-dash"/>
      <text x="95" y="98" font-size="11.5" font-weight="bold" fill="#1a3a5c" text-anchor="middle">Inlet: 60 bar, 45°C</text>
      <text x="95" y="158" font-size="10.5" fill="#4a5568" text-anchor="middle" id="svg-up-dp">Dew Pt: 38.0°C</text>

      <!-- J-T Regulator Valve -->
      <polygon points="170,98 215,126 170,154" fill="#2c5282" stroke="#1a3a5c" stroke-width="1.2"/>
      <polygon points="260,98 215,126 260,154" fill="#2c5282" stroke="#1a3a5c" stroke-width="1.2"/>
      <line x1="215" y1="126" x2="215" y2="74" stroke="#1a3a5c" stroke-width="3.2"/>
      <circle cx="215" cy="64" r="15" fill="#fff" stroke="#1a3a5c" stroke-width="2.5"/>
      <text x="215" y="68" font-size="10" font-weight="bold" fill="#1a3a5c" text-anchor="middle">PCV</text>
      <text x="215" y="172" font-size="11.5" font-weight="bold" fill="#c05621" text-anchor="middle" id="svg-dp-drop">-25 bar (J-T)</text>

      <!-- Post-Valve Cold Pipe -->
      <rect x="260" y="110" width="125" height="32" fill="url(#pipeColdGrad)" id="svg-cold-pipe" rx="4" stroke="#3182ce" stroke-width="1.2"/>
      <!-- Cold pulse overlay -->
      <rect x="260" y="110" width="125" height="32" fill="#63b3ed" id="svg-cold-pulse" rx="4" class="cold-pulse" opacity="0.25"/>
      <line x1="262" y1="126" x2="383" y2="126" stroke="#2b6cb0" stroke-width="3.5" class="flow-dash"/>
      <text x="322" y="98" font-size="11.5" font-weight="bold" fill="#1a3a5c" text-anchor="middle" id="svg-sep-in">35 bar, 35.0°C</text>
      <text x="322" y="158" font-size="10.5" fill="#4a5568" text-anchor="middle" id="svg-down-dp">Dew Pt: 30.0°C</text>

      <!-- Inlet Separator Vessel -->
      <rect x="385" y="42" width="115" height="188" rx="36" fill="url(#vesselGrad)" stroke="#2c5282" stroke-width="3"/>
      <!-- Demister Mesh Pad -->
      <rect x="390" y="80" width="105" height="18" fill="#a0aec0" stroke="#4a5568" stroke-width="1.2" stroke-dasharray="4,2" id="svg-mesh"/>
      <text x="442" y="72" font-size="10" font-weight="bold" fill="#2d3748" text-anchor="middle">Mesh Pad</text>
      <!-- Liquid Level with slosh -->
      <g class="liq-slosh">
        <path d="M 388 192 Q 442 186 497 192 L 497 204 A 34 34 0 0 1 388 204 Z" fill="#3182ce" id="svg-liq-pool"/>
      </g>
      <!-- Falling drops from flooded mesh pad -->
      <g id="svg-falling-drops"></g>
      <text x="442" y="250" font-size="11" font-weight="bold" fill="#1a3a5c" text-anchor="middle">Inlet Separator</text>
      <text x="442" y="150" font-size="10.5" font-weight="bold" fill="#22543d" text-anchor="middle" id="svg-tc">TC: 30.0°C (OK)</text>

      <!-- Overhead Suction Line to Compressor -->
      <path d="M 442 42 L 442 20 L 650 20 L 650 96" fill="none" stroke="#cbd5e0" stroke-width="20" stroke-linejoin="round" id="svg-suct-pipe"/>
      <!-- Suction inner flow line -->
      <path d="M 442 82 L 442 20 L 650 20 L 650 96" fill="none" stroke="#4a5568" stroke-width="3.5" class="flow-dash" id="svg-suct-flow"/>
      <text x="546" y="13" font-size="10.5" font-weight="bold" fill="#1a3a5c" text-anchor="middle" id="svg-carryover-lbl">Dry Gas to Suction</text>

      <!-- Compressor Housing -->
      <g id="comp-housing">
        <polygon points="602,96 695,72 695,168 602,144" fill="#e2e8f0" stroke="#1a3a5c" stroke-width="3"/>
        <circle cx="648" cy="120" r="34" fill="#edf2f7" stroke="#2c5282" stroke-width="2.2"/>
        <!-- Impeller Rotor: 8 curved blades + 1 orange marker blade -->
        <g id="svg-impeller" transform="translate(648,120)">
          <g id="impeller-rotor">
            <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="0.85s" repeatCount="indefinite"/>
            <!-- 7 blue/silver curved blades -->
            <path d="M 0 -23 Q 10 -12 5 2 L -1 2 Q -2 -9 -9 -17 Z" fill="#2c5282" stroke="#1a3a5c" stroke-width="0.8"/>
            <path d="M 0 -23 Q 10 -12 5 2 L -1 2 Q -2 -9 -9 -17 Z" fill="#2c5282" stroke="#1a3a5c" stroke-width="0.8" transform="rotate(45)"/>
            <path d="M 0 -23 Q 10 -12 5 2 L -1 2 Q -2 -9 -9 -17 Z" fill="#2c5282" stroke="#1a3a5c" stroke-width="0.8" transform="rotate(90)"/>
            <path d="M 0 -23 Q 10 -12 5 2 L -1 2 Q -2 -9 -9 -17 Z" fill="#2c5282" stroke="#1a3a5c" stroke-width="0.8" transform="rotate(135)"/>
            <path d="M 0 -23 Q 10 -12 5 2 L -1 2 Q -2 -9 -9 -17 Z" fill="#2c5282" stroke="#1a3a5c" stroke-width="0.8" transform="rotate(180)"/>
            <path d="M 0 -23 Q 10 -12 5 2 L -1 2 Q -2 -9 -9 -17 Z" fill="#2c5282" stroke="#1a3a5c" stroke-width="0.8" transform="rotate(225)"/>
            <path d="M 0 -23 Q 10 -12 5 2 L -1 2 Q -2 -9 -9 -17 Z" fill="#2c5282" stroke="#1a3a5c" stroke-width="0.8" transform="rotate(270)"/>
            <!-- 1 highlighted orange reference blade so rotation is unmistakable -->
            <path d="M 0 -23 Q 10 -12 5 2 L -1 2 Q -2 -9 -9 -17 Z" fill="#f6ad55" stroke="#c05621" stroke-width="1.2" transform="rotate(315)"/>
            <circle cx="0" cy="0" r="5.5" fill="#1a3a5c" stroke="#fff" stroke-width="1.5"/>
          </g>
        </g>
        <!-- Erosion spark group -->
        <g id="svg-sparks"></g>
      </g>

      <text x="648" y="190" font-size="11" font-weight="bold" fill="#1a3a5c" text-anchor="middle">Centrifugal Compressor</text>
      <text x="648" y="206" font-size="10.5" font-weight="bold" fill="#22543d" text-anchor="middle" id="svg-imp-status">Impeller: Intact (100%)</text>

      <!-- Dynamic Liquid Droplets along suction path (continuous animateMotion) -->
      <g id="svg-droplets"></g>
    </svg>
  </div>

  <div class="row">
    <div class="card">
      <h2>Process Sliders</h2>
      <div class="slider-wrap">
        <div class="slider-header">
          <span class="slider-label">Regulator Pressure Drop ΔP (bar)</span>
          <span class="slider-value" id="jt-dp-disp">25 bar</span>
        </div>
        <input type="range" id="jt-dp" min="10" max="40" step="1" value="25">
      </div>
      <div class="slider-wrap">
        <div class="slider-header">
          <span class="slider-label">Exposure Time (Months)</span>
          <span class="slider-value" id="jt-months-disp">1 mo</span>
        </div>
        <input type="range" id="jt-months" min="0" max="12" step="1" value="1">
      </div>
    </div>

    <div class="card">
      <h2>Operating Disturbances &amp; Safeguards (Toggles)</h2>
      <div class="switch-row">
        <div class="switch-info">
          <div class="switch-title">🌙 Cold Night Ambient Drop (-6 °C)</div>
          <div class="switch-desc">Drops post-valve gas temperature into the two-phase envelope</div>
        </div>
        <label class="switch"><input type="checkbox" id="jt-coldnight"><span class="switch-track"></span></label>
      </div>
      <div class="switch-row">
        <div class="switch-info">
          <div class="switch-title">🛢️ Heavier Well Online (+4 °C Dew Point)</div>
          <div class="switch-desc">Rich C5+ hydrocarbons raise the hydrocarbon dew point curve</div>
        </div>
        <label class="switch"><input type="checkbox" id="jt-heavywell"><span class="switch-track"></span></label>
      </div>
      <div class="switch-row">
        <div class="switch-info">
          <div class="switch-title">🔥 Safeguard: Upstream Line Heater (+15 °C)</div>
          <div class="switch-desc">Preheats gas before J-T expansion to maintain superheat margin</div>
        </div>
        <label class="switch"><input type="checkbox" id="jt-heater"><span class="switch-track"></span></label>
      </div>
    </div>
  </div>

  <div class="card">
    <h2>Live Thermodynamic &amp; Mechanical Diagnosis</h2>
    <div class="row three" style="margin-bottom:6px;">
      <div class="key-tile" id="tile-jt-margin"><div class="key-lbl">Dew Point Margin</div><div class="key-num" id="res-jt-margin">+5.0 °C</div></div>
      <div class="key-tile" id="tile-jt-mesh"><div class="key-lbl">Mesh Pad Status</div><div class="key-num" id="res-jt-mesh">Normal</div></div>
      <div class="key-tile" id="tile-jt-eff"><div class="key-lbl">Compressor Efficiency</div><div class="key-num" id="res-jt-eff">84.0%</div></div>
    </div>
    <div class="output" id="jt-out"></div>
    <div class="verdict ok" id="jt-verdict"></div>
  </div>
</section>

<!-- PINCH PANELS -->
<section id="pinch-streams" class="panel">
  <div class="case-highlight">
    <h3>Default case — Alhajri et al. (2021), Kuwait refinery atmospheric CDU</h3>
    <p><strong>Plant:</strong> 170,000 bbl/d Kuwaiti crude (32° API), three-stage preheat. 19 exchangers in two parallel trains.</p>
    <p><strong>Current energy:</strong> furnace duty 93.06 MW; air/water coolers 75.5 MW. Paper's pinch target at ΔTmin = 12.5 °C: <strong>68.07 MW</strong> hot / <strong>50.66 MW</strong> cold — a 26.8% saving on hot utility.</p>
    <p><strong>Paper's retrofit:</strong> moving E1 above the pinch → 4 MW saving ($783k/y, payback 0.57 y). Full retrofit → 10.38 MW saving ($2.03M/y, payback 0.87 y).</p>
  </div>

  <div class="card">
    <h2>ΔTmin and current duty</h2>
    <div class="slider-wrap">
      <div class="slider-header">
        <span class="slider-label">ΔTmin — minimum approach temperature (°C)</span>
        <span class="slider-value" id="dtmin-disp">12.5</span>
      </div>
      <input type="range" id="dtmin" min="5" max="40" step="0.5" value="12.5">
      <div class="note" style="margin-top:8px;">
        <strong>Manual note.</strong> ΔTmin is the minimum temperature difference between hot and cold streams inside any exchanger. Small ΔTmin → less utility but more heat-transfer area. Paper uses 12.5 °C for this CDU.
      </div>
    </div>
    <div class="row">
      <div class="field"><label>Current furnace duty (MW)</label><input type="number" id="currentFurnace" value="93.06" step="0.1"></div>
      <div class="field"><label>Current cooling duty (MW)</label><input type="number" id="currentCooling" value="75.5" step="0.1"></div>
    </div>
    <div class="switch-row">
      <div class="switch-info">
        <div class="switch-title">↻ Sync from Basis Reconciliation</div>
        <div class="switch-desc">Use corrected fuel energy from the Basis module as the current furnace duty</div>
      </div>
      <label class="switch">
        <input type="checkbox" id="sync-basis">
        <span class="switch-track"></span>
      </label>
    </div>
  </div>

  <div class="card">
    <h2>Hot streams (to be cooled)</h2>
    <table class="stream" id="hot-table">
      <thead><tr><th style="width:120px">Name</th><th>Ts (°C)</th><th>Tt (°C)</th><th>CP (MW/K)</th><th>Duty (MW)</th></tr></thead>
      <tbody id="hot-tbody"></tbody>
    </table>
  </div>

  <div class="card">
    <h2>Cold streams (to be heated)</h2>
    <table class="stream" id="cold-table">
      <thead><tr><th style="width:120px">Name</th><th>Ts (°C)</th><th>Tt (°C)</th><th>CP (MW/K)</th><th>Duty (MW)</th></tr></thead>
      <tbody id="cold-tbody"></tbody>
    </table>
  </div>

  <div class="card">
    <h2>Live targeting</h2>
    <div class="row three" style="margin-bottom:6px;">
      <div class="key-tile highlight"><div class="key-lbl">Q<sub>H,min</sub></div><div class="key-num" id="res-qhmin">—</div></div>
      <div class="key-tile highlight"><div class="key-lbl">Q<sub>C,min</sub></div><div class="key-num" id="res-qcmin">—</div></div>
      <div class="key-tile good"><div class="key-lbl">Savings vs current</div><div class="key-num" id="res-savings">—</div></div>
    </div>
    <div class="output" id="streams-out"></div>
    <div class="verdict ok" id="streams-verdict"></div>
  </div>
</section>

<section id="pinch-pta" class="panel">
  <div class="card">
    <h2>Problem Table Algorithm</h2>
    <p class="sub">Shifted temperatures (hot − ΔTmin/2, cold + ΔTmin/2). Cascade from top; pinch where cascade is most negative.</p>
    <div style="overflow-x:auto;">
      <table class="pta" id="pta-table">
        <thead><tr><th>T low</th><th>T high</th><th>ΔT</th><th>ΣCP hot</th><th>ΣCP cold</th><th>ΔH (MW)</th><th>Cascade (MW)</th><th>Shifted</th></tr></thead>
        <tbody id="pta-tbody"></tbody>
      </table>
    </div>
    <div class="output" id="pta-out"></div>
  </div>
</section>

<section id="pinch-composite" class="panel">
  <div class="card">
    <h2>Composite Curves (T–H)</h2>
    <div id="composite-plot" class="chart-svg"></div>
    <div class="output" id="composite-out"></div>
  </div>
</section>

<section id="pinch-gcc" class="panel">
  <div class="card">
    <h2>Grand Composite Curve</h2>
    <div id="gcc-plot" class="chart-svg"></div>
    <div class="output" id="gcc-out"></div>
  </div>
</section>

<section id="pinch-violations" class="panel">
  <div class="card">
    <h2>Pinch Violations — Cost of Heat Crossing the Pinch</h2>
    <div class="slider-wrap">
      <div class="slider-header">
        <span class="slider-label">Cross-pinch heat transfer (MW)</span>
        <span class="slider-value" id="viol-disp">5.5 MW</span>
      </div>
      <input type="range" id="violA" min="0" max="20" step="0.5" value="5.5">
    </div>
    <div class="output" id="viol-out"></div>
    <div class="verdict" id="viol-verdict"></div>
  </div>
</section>

<section id="pinch-scenarios" class="panel">
  <div class="card">
    <h2>Pre-built scenarios</h2>
    <div id="scenario-buttons"></div>
    <div id="scenario-desc" class="note" style="margin-top:10px;"></div>
  </div>
</section>

<!-- CHP PANELS -->
<section id="chp-efficiency" class="panel">
  <div class="case-highlight">
    <h3>Default case study — European refinery, pinch-led CHP retrofit</h3>
    <p><strong>What pinch analysis found:</strong> Steam generators were originally located <em>above</em> the process pinch. Relocating them <em>below</em> the pinch increased crude preheat temperature without adding a furnace.</p>
    <p><strong>What CHP was built:</strong> A backpressure steam turbine using the relocated waste-heat steam. Electrical output <strong>~200 kW</strong>, thermal output <strong>~450 kW</strong> at 8 bar.</p>
    <p><strong>Reported result:</strong> $380/hour savings = <strong>$3.2 million per year</strong>.</p>
  </div>

  <div class="card">
    <h2>CHP inputs</h2>
    <div class="slider-wrap">
      <div class="slider-header">
        <span class="slider-label">Fuel input to CHP (kW)</span>
        <span class="slider-value" id="fuelIn-disp">1,000 kW</span>
      </div>
      <input type="range" id="fuelIn" min="100" max="10000" step="100" value="1000">
    </div>
    <div class="slider-wrap">
      <div class="slider-header">
        <span class="slider-label">Electrical efficiency η_e</span>
        <span class="slider-value" id="etaE-disp">0.20</span>
      </div>
      <input type="range" id="etaE" min="0.10" max="0.55" step="0.01" value="0.20">
    </div>
    <div class="slider-wrap">
      <div class="slider-header">
        <span class="slider-label">Thermal efficiency η_th</span>
        <span class="slider-value" id="etaTh-disp">0.45</span>
      </div>
      <input type="range" id="etaTh" min="0.20" max="0.65" step="0.01" value="0.45">
    </div>
    <div class="note" id="sum-warning"></div>
  </div>

  <div class="card">
    <h2>Reference (separate) generation inputs</h2>
    <div class="slider-wrap">
      <div class="slider-header">
        <span class="slider-label">Grid electrical efficiency η_grid</span>
        <span class="slider-value" id="etaGrid-disp">0.55</span>
      </div>
      <input type="range" id="etaGrid" min="0.30" max="0.65" step="0.01" value="0.55">
    </div>
    <div class="slider-wrap">
      <div class="slider-header">
        <span class="slider-label">Boiler thermal efficiency η_boiler</span>
        <span class="slider-value" id="etaBoiler-disp">0.90</span>
      </div>
      <input type="range" id="etaBoiler" min="0.70" max="0.99" step="0.01" value="0.90">
    </div>
  </div>

  <div class="card">
    <h2>Live result</h2>
    <div class="row three" style="margin-bottom:6px;">
      <div class="key-tile" id="tile-pes"><div class="key-lbl">Primary Energy Saving</div><div class="key-num" id="res-pes">—</div></div>
      <div class="key-tile"><div class="key-lbl">Electrical output</div><div class="key-num" id="res-P">—</div></div>
      <div class="key-tile"><div class="key-lbl">Thermal output</div><div class="key-num" id="res-Q">—</div></div>
    </div>
    <div class="output" id="eff-out"></div>
    <div class="verdict" id="eff-verdict"></div>
    <div class="formula">PES = 1 - F_CHP / (P/η_grid + Q_used/η_boiler)
P_CHP = F_CHP × η_e    Q_CHP = F_CHP × η_th</div>
  </div>

  <div class="card">
    <h2>Energy flow comparison</h2>
    <div class="bar-chart" id="flow-chart"></div>
  </div>
</section>

<section id="chp-heat" class="panel">
  <div class="card">
    <h2>The make-or-break variable — is the heat used?</h2>
    <div class="slider-wrap">
      <div class="slider-header">
        <span class="slider-label">Heat demand as fraction of CHP thermal output</span>
        <span class="slider-value" id="heatFrac-disp">1.00×</span>
      </div>
      <input type="range" id="heatFrac" min="0" max="2" step="0.05" value="1.00">
    </div>
    <div class="row three" style="margin-bottom:6px;">
      <div class="key-tile" id="tile-heatPES"><div class="key-lbl">PES at this demand</div><div class="key-num" id="res-heatPES">—</div></div>
      <div class="key-tile"><div class="key-lbl">Heat used</div><div class="key-num" id="res-heatUsed">—</div></div>
      <div class="key-tile"><div class="key-lbl">Heat dumped</div><div class="key-num" id="res-heatDumped">—</div></div>
    </div>
    <div class="output" id="heat-out"></div>
    <div class="verdict" id="heat-verdict"></div>
  </div>

  <div class="card">
    <h2>Power-to-heat ratio</h2>
    <div class="formula">CHP P/Q ratio = η_e / η_th</div>
    <div class="output" id="ratio-out"></div>
  </div>
</section>

<section id="chp-economics" class="panel">
  <div class="card">
    <h2>Prices and running hours</h2>
    <div class="row">
      <div class="field"><label>Fuel price ($/kWh fuel)</label><input type="number" id="priceFuel" value="0.025" step="0.001" min="0"></div>
      <div class="field"><label>Grid electricity price ($/kWh)</label><input type="number" id="priceElec" value="0.120" step="0.005" min="0"></div>
    </div>
    <div class="row">
      <div class="field"><label>Operating hours per year</label><input type="number" id="hours" value="8000" step="100" min="1"></div>
      <div class="field"><label>Heat demand fraction</label><input type="number" id="heatFracEco" value="1.00" step="0.05" min="0" max="2"></div>
    </div>
    <div class="output" id="econ-out"></div>
    <div class="verdict" id="econ-verdict"></div>
  </div>
</section>

<section id="chp-limits" class="panel">
  <div class="card">
    <h2>When CHP is not beneficial</h2>
    <div class="limit-card ok" id="lim-nolimit-card">
      <h3>Limitation 0 — None (baseline)</h3>
      <p>All CHP heat is used. PES = <span class="limit-metric" id="lim-base-pes">—</span>, savings = <span class="limit-metric" id="lim-base-money">—</span>.</p>
    </div>
    <div class="switch-row">
      <div class="switch-info"><div class="switch-title">1. No heat demand at all</div><div class="switch-desc">All CHP heat is dumped</div></div>
      <label class="switch"><input type="checkbox" id="lim-noheat"><span class="switch-track"></span></label>
    </div>
    <div class="switch-row">
      <div class="switch-info"><div class="switch-title">2. Low power-to-heat site</div><div class="switch-desc">Needs 0.3 heat : 1 power</div></div>
      <label class="switch"><input type="checkbox" id="lim-lowratio"><span class="switch-track"></span></label>
    </div>
    <div class="switch-row">
      <div class="switch-info"><div class="switch-title">3. Summer heat demand drops to 20%</div><div class="switch-desc">Seasonal swings</div></div>
      <label class="switch"><input type="checkbox" id="lim-seasonal"><span class="switch-track"></span></label>
    </div>
    <div class="switch-row">
      <div class="switch-info"><div class="switch-title">4. Long heat distribution (500 m)</div><div class="switch-desc">5% heat loss</div></div>
      <label class="switch"><input type="checkbox" id="lim-distance"><span class="switch-track"></span></label>
    </div>
    <div class="switch-row">
      <div class="switch-info"><div class="switch-title">5. Modern efficient grid (η_grid = 0.60)</div><div class="switch-desc">Higher reference efficiency</div></div>
      <label class="switch"><input type="checkbox" id="lim-goodgrid"><span class="switch-track"></span></label>
    </div>
    <div class="switch-row">
      <div class="switch-info"><div class="switch-title">6. Old steam-turbine CHP (η_e = 0.25)</div><div class="switch-desc">Legacy equipment</div></div>
      <label class="switch"><input type="checkbox" id="lim-oldchp"><span class="switch-track"></span></label>
    </div>
    <div id="lim-results"></div>
    <div class="verdict" id="limits-verdict"></div>
  </div>
</section>

<section id="chp-scenarios" class="panel">
  <div class="card">
    <h2>Pre-built scenarios</h2>
    <div id="scenario-buttons-chp" style="margin-bottom: 10px;"></div>
    <div id="scenario-desc-chp" class="note" style="margin-bottom:10px;"></div>
    <div id="scenario-out-chp"></div>
  </div>
</section>

<!-- BASIS PANELS -->
<section id="basis-fuel" class="panel">
  <div class="card">
    <h2>1 · Fuel Gas Basis — LHV / HHV, Reference, Wet/Dry</h2>
    <div class="row">
      <div class="field"><label>Measured fuel flow (Sm³/h)</label><input type="number" id="f_flow" value="2500" step="1"></div>
      <div class="field"><label>Gas molecular weight (kg/kmol)</label><input type="number" id="f_mw" value="17.58" step="0.01"></div>
    </div>
    <div class="row">
      <div class="field">
        <label>Heating value basis</label>
        <div class="segmented">
          <input type="radio" name="f_hv" id="f_lhv" value="LHV" checked><label for="f_lhv">LHV</label>
          <input type="radio" name="f_hv" id="f_hhv" value="HHV"><label for="f_hhv">HHV</label>
        </div>
      </div>
      <div class="field"><label>LHV value (kJ/kg)</label><input type="number" id="f_lhv_val" value="48000" step="100"></div>
    </div>
    <div class="row">
      <div class="field">
        <label>Standard-volume reference</label>
        <div class="segmented">
          <input type="radio" name="f_ref" id="f_ref15" value="15" checked><label for="f_ref15">15 °C</label>
          <input type="radio" name="f_ref" id="f_ref0" value="0"><label for="f_ref0">0 °C</label>
          <input type="radio" name="f_ref" id="f_ref20" value="20"><label for="f_ref20">20 °C</label>
        </div>
      </div>
      <div class="field">
        <label>Meter reading reference</label>
        <div class="segmented">
          <input type="radio" name="f_mref" id="f_mref15" value="15" checked><label for="f_mref15">15 °C</label>
          <input type="radio" name="f_mref" id="f_mref0" value="0"><label for="f_mref0">0 °C</label>
          <input type="radio" name="f_mref" id="f_mref20" value="20"><label for="f_mref20">20 °C</label>
        </div>
      </div>
    </div>
    <div class="output" id="f_out"></div>
    <div class="verdict ok" id="f_verdict"></div>
  </div>
</section>

<section id="basis-meter" class="panel">
  <div class="card">
    <h2>2 · Meter Correction — Orifice Bias + Water Vapour</h2>
    <div class="row">
      <div class="field"><label>Raw dry-gas meter reading (m³/h)</label><input type="number" id="m_dry" value="150000" step="1"></div>
      <div class="field"><label>Raw wet-feed meter reading (m³/h)</label><input type="number" id="m_wet" value="155000" step="1"></div>
    </div>
    <div class="row">
      <div class="field">
        <label>Calibration gas</label>
        <div class="segmented">
          <input type="radio" name="m_cal" id="m_cal_n2" value="28.0" checked><label for="m_cal_n2">N₂ (28.0)</label>
          <input type="radio" name="m_cal" id="m_cal_air" value="28.96"><label for="m_cal_air">Air (28.96)</label>
          <input type="radio" name="m_cal" id="m_cal_ch4" value="16.04"><label for="m_cal_ch4">CH₄ (16.04)</label>
        </div>
      </div>
      <div class="field"><label>Actual gas MW (kg/kmol)</label><input type="number" id="m_actmw" value="16.5" step="0.01"></div>
    </div>
    <div class="switch-row">
      <div class="switch-info"><div class="switch-title">Apply orifice MW bias correction?</div><div class="switch-desc">sqrt(MW_actual / MW_cal)</div></div>
      <label class="switch"><input type="checkbox" id="m_bias" checked><span class="switch-track"></span></label>
    </div>
    <div class="switch-row">
      <div class="switch-info"><div class="switch-title">Apply reference-temperature correction?</div><div class="switch-desc">288.15 / (T + 273.15)</div></div>
      <label class="switch"><input type="checkbox" id="m_tcorr" checked><span class="switch-track"></span></label>
    </div>
    <div class="switch-row">
      <div class="switch-info"><div class="switch-title">Apply water-removal subtraction?</div><div class="switch-desc">Remove H₂O vapour fraction</div></div>
      <label class="switch"><input type="checkbox" id="m_water" checked><span class="switch-track"></span></label>
    </div>
    <div class="row">
      <div class="field"><label>Actual gas temperature (°C)</label><input type="number" id="m_temp" value="30" step="0.1"></div>
      <div class="field"><label>Water vapour partial pressure (bar)</label><input type="number" id="m_ph2o" value="0.042" step="0.001"></div>
    </div>
    <div class="field"><label>Total pressure (bar)</label><input type="number" id="m_p" value="1.01325" step="0.0001"></div>
    <div class="output" id="m_out"></div>
    <div class="verdict ok" id="m_verdict"></div>
  </div>
</section>

<section id="basis-combustion" class="panel">
  <div class="card">
    <h2>3 · Combustion Air — O₂ Dry vs Wet, Excess Air</h2>
    <div class="row">
      <div class="field"><label>Fuel gas flow (kmol/h)</label><input type="number" id="c_fuel" value="100" step="0.1"></div>
      <div class="field"><label>Fuel CH₄ fraction (mol %)</label><input type="number" id="c_ch4" value="100" step="0.1"></div>
    </div>
    <div class="row">
      <div class="field"><label>Fuel C₂H₆ fraction (mol %)</label><input type="number" id="c_c2" value="0" step="0.1"></div>
      <div class="field"><label>Fuel C₃H₈ fraction (mol %)</label><input type="number" id="c_c3" value="0" step="0.1"></div>
    </div>
    <div class="row">
      <div class="field"><label>Measured stack O₂ (mol %)</label><input type="number" id="c_o2" value="4.5" step="0.1"></div>
      <div class="field">
        <label>O₂ reading basis</label>
        <div class="segmented">
          <input type="radio" name="c_obasis" id="c_o2dry" value="dry" checked><label for="c_o2dry">Dry</label>
          <input type="radio" name="c_obasis" id="c_o2wet" value="wet"><label for="c_o2wet">Wet</label>
        </div>
      </div>
    </div>
    <div class="output" id="c_out"></div>
    <div class="verdict ok" id="c_verdict"></div>
  </div>
</section>

<section id="basis-compressor" class="panel">
  <div class="card">
    <h2>4 · Compressor Efficiency — the k Trap</h2>
    <div class="row">
      <div class="field"><label>Suction temperature T₁ (K)</label><input type="number" id="k_t1" value="300" step="0.1"></div>
      <div class="field"><label>Discharge temperature T₂ (K)</label><input type="number" id="k_t2" value="428" step="0.1"></div>
    </div>
    <div class="row">
      <div class="field"><label>Suction pressure P₁ (bar)</label><input type="number" id="k_p1" value="20" step="0.01"></div>
      <div class="field"><label>Discharge pressure P₂ (bar)</label><input type="number" id="k_p2" value="80" step="0.01"></div>
    </div>
    <div class="row">
      <div class="field"><label>Design k</label><input type="number" id="k_design" value="1.30" step="0.01"></div>
      <div class="field"><label>Actual k (from GC)</label><input type="number" id="k_actual" value="1.24" step="0.01"></div>
    </div>
    <div class="row">
      <div class="field">
        <label>Which k does the dashboard use?</label>
        <div class="segmented">
          <input type="radio" name="k_used" id="k_use_design" value="design" checked><label for="k_use_design">Design k</label>
          <input type="radio" name="k_used" id="k_use_actual" value="actual"><label for="k_use_actual">Actual k</label>
        </div>
      </div>
      <div class="field"><label>Shaft power (kW)</label><input type="number" id="k_power" value="3600" step="10"></div>
    </div>
    <div class="output" id="k_out"></div>
    <div class="verdict" id="k_verdict"></div>
  </div>
</section>

<section id="basis-letdown" class="panel">
  <div class="card">
    <h2>5 · Pressure Letdown — JT Cooling and Exergy</h2>
    <div class="row">
      <div class="field"><label>Mass flow (kg/s)</label><input type="number" id="l_flow" value="30" step="0.1"></div>
      <div class="field"><label>Inlet temperature (°C)</label><input type="number" id="l_t1" value="45" step="0.1"></div>
    </div>
    <div class="row">
      <div class="field"><label>Upstream pressure (bar)</label><input type="number" id="l_p1" value="70" step="0.1"></div>
      <div class="field"><label>Downstream pressure (bar)</label><input type="number" id="l_p2" value="30" step="0.1"></div>
    </div>
    <div class="row">
      <div class="field">
        <label>Joule–Thomson coefficient (°C/bar)</label>
        <div class="segmented">
          <input type="radio" name="l_mu" id="l_mu_lean" value="0.4" checked><label for="l_mu_lean">Lean (0.4)</label>
          <input type="radio" name="l_mu" id="l_mu_rich" value="0.55"><label for="l_mu_rich">Rich (0.55)</label>
        </div>
      </div>
      <div class="field"><label>Hydrate formation temp (°C)</label><input type="number" id="l_thyd" value="15" step="0.1"></div>
    </div>
    <div class="row">
      <div class="field"><label>Gas constant R (kJ/(kg·K))</label><input type="number" id="l_r" value="0.518" step="0.001"></div>
      <div class="field"><label>Environment T₀ (K)</label><input type="number" id="l_t0" value="298" step="0.1"></div>
    </div>
    <div class="switch-row">
      <div class="switch-info"><div class="switch-title">Apply preheating to avoid hydrates?</div><div class="switch-desc">Compute duty required</div></div>
      <label class="switch"><input type="checkbox" id="l_preheat"><span class="switch-track"></span></label>
    </div>
    <div class="field"><label>Required hydrate margin (°C)</label><input type="number" id="l_margin" value="5" step="0.5"></div>
    <div class="output" id="l_out"></div>
    <div class="verdict" id="l_verdict"></div>
  </div>
</section>

<section id="basis-summary" class="panel">
  <div class="card">
    <h2>6 · Combined Summary — All Corrections at Once</h2>
    <div class="row three">
      <div class="field"><label>Raw fuel energy input (MW)</label><input type="number" id="s_raw" value="24.8" step="0.1"></div>
      <div class="field"><label>Meter bias factor</label><input type="number" id="s_bias" value="0.767" step="0.001"></div>
      <div class="field"><label>Composition correction factor</label><input type="number" id="s_comp" value="0.937" step="0.001"></div>
    </div>
    <div class="row">
      <div class="field">
        <label>Heating value basis</label>
        <div class="segmented">
          <input type="radio" name="s_hv" id="s_lhv" value="LHV" checked><label for="s_lhv">LHV</label>
          <input type="radio" name="s_hv" id="s_hhv" value="HHV"><label for="s_hhv">HHV</label>
        </div>
      </div>
      <div class="field">
        <label>Reference basis</label>
        <div class="segmented">
          <input type="radio" name="s_ref" id="s_ref15" value="15" checked><label for="s_ref15">15 °C</label>
          <input type="radio" name="s_ref" id="s_ref0" value="0"><label for="s_ref0">0 °C</label>
        </div>
      </div>
    </div>
    <div class="switch-row">
      <div class="switch-info"><div class="switch-title">Apply meter bias correction?</div></div>
      <label class="switch"><input type="checkbox" id="s_apply_bias" checked><span class="switch-track"></span></label>
    </div>
    <div class="switch-row">
      <div class="switch-info"><div class="switch-title">Apply composition correction?</div></div>
      <label class="switch"><input type="checkbox" id="s_apply_comp" checked><span class="switch-track"></span></label>
    </div>
    <div class="output" id="s_out"></div>
    <div class="verdict" id="s_verdict"></div>
  </div>
</section>

<!-- DASHBOARD -->
<section id="dashboard" class="panel active">
  <div class="crosslink-banner">
    <span class="arrow">🔗</span>
    <div class="text">
      <strong>Cross-link active.</strong> When "Sync from Basis Reconciliation" is ON in the Pinch module, the corrected fuel energy from Tab 6 automatically flows into the Pinch current furnace duty.
    </div>
  </div>

  <div class="dash-grid">
    <div class="dash-card" onclick="gotoSection('pinch')">
      <h3>🔥 Pinch Analysis</h3>
      <div class="kpi-label">Q<sub>H,min</sub> (target)</div>
      <div class="kpi" id="dash-pinch-qh">—</div>
      <div class="row-kpi"><span>Savings vs current</span><span class="v" id="dash-pinch-sav">—</span></div>
      <div class="row-kpi"><span>ΔTmin</span><span class="v" id="dash-pinch-dt">—</span></div>
      <div class="row-kpi"><span>Pinch (hot side)</span><span class="v" id="dash-pinch-pinch">—</span></div>
    </div>

    <div class="dash-card" onclick="gotoSection('chp')">
      <h3>⚡ CHP Analysis</h3>
      <div class="kpi-label">Primary Energy Saving</div>
      <div class="kpi" id="dash-chp-pes">—</div>
      <div class="row-kpi"><span>Annual savings</span><span class="v" id="dash-chp-money">—</span></div>
      <div class="row-kpi"><span>Power / heat ratio</span><span class="v" id="dash-chp-ratio">—</span></div>
      <div class="row-kpi"><span>η total</span><span class="v" id="dash-chp-eta">—</span></div>
    </div>

    <div class="dash-card" onclick="gotoSection('basis')">
      <h3>🧮 Basis Reconciliation</h3>
      <div class="kpi-label">Corrected fuel energy</div>
      <div class="kpi" id="dash-basis-Q">—</div>
      <div class="row-kpi"><span>Raw fuel energy</span><span class="v" id="dash-basis-raw">—</span></div>
      <div class="row-kpi"><span>Bias factor</span><span class="v" id="dash-basis-bias">—</span></div>
      <div class="row-kpi"><span>Comp factor</span><span class="v" id="dash-basis-comp">—</span></div>
    </div>

    <div class="dash-card" onclick="gotoSection('jt')">
      <h3>🛢️ Gas Plant J-T</h3>
      <div class="kpi-label">Dew Point Margin</div>
      <div class="kpi" id="dash-jt-margin">—</div>
      <div class="row-kpi"><span>Mesh Pad</span><span class="v" id="dash-jt-mesh">—</span></div>
      <div class="row-kpi"><span>Compressor Eff.</span><span class="v" id="dash-jt-eff">—</span></div>
      <div class="row-kpi"><span>Impeller Health</span><span class="v" id="dash-jt-health">—</span></div>
    </div>
  </div>

  <div class="card" style="margin-top:16px;">
    <h2>Live values from all four modules</h2>
    <div class="output" id="dash-detail"></div>
  </div>
</section>

</main>

<footer>
  <div class="signature">
    Dr. Amjad A Shah, BSc, MSc, MPhil, PhD, FHEA, SPE, MEI, CEng
    &nbsp;·&nbsp;
    <a href="mailto:petromentor1@gmail.com">petromentor1@gmail.com</a>
  </div>
  <div class="credit">
    Refinery Pinch · CHP · Basis · J-T — Integrated Simulator · Data from Alhajri et al. (2021) and the Day 1 / Day 2 workbook
  </div>
</footer>

<script>
/* NAVIGATION */
const topNav = document.getElementById('top-nav');
const subNavs = { pinch: document.getElementById('sub-pinch'), chp: document.getElementById('sub-chp'), basis: document.getElementById('sub-basis') };
const dashPanel = document.getElementById('dashboard');
const jtPanel = document.getElementById('jt-main');

function gotoSection(section) {
  topNav.querySelectorAll('button').forEach(b => b.classList.toggle('active', b.dataset.section === section));
  Object.values(subNavs).forEach(n => n.dataset.active = 'false');
  document.querySelectorAll('.panel').forEach(p => p.classList.remove('active'));
  if (section === 'dashboard') {
    dashPanel.classList.add('active');
    updateDashboard();
  } else if (section === 'jt') {
    jtPanel.classList.add('active');
    recalcJT();
  } else {
    subNavs[section].dataset.active = 'true';
    const activeTab = subNavs[section].querySelector('button.active');
    if (activeTab) document.getElementById(activeTab.dataset.tab).classList.add('active');
  }
}

topNav.querySelectorAll('button').forEach(btn => {
  btn.addEventListener('click', () => gotoSection(btn.dataset.section));
});

Object.values(subNavs).forEach(nav => {
  nav.querySelectorAll('button').forEach(btn => {
    btn.addEventListener('click', () => {
      nav.querySelectorAll('button').forEach(b => b.classList.remove('active'));
      document.querySelectorAll('.panel').forEach(p => p.classList.remove('active'));
      btn.classList.add('active');
      document.getElementById(btn.dataset.tab).classList.add('active');
    });
  });
});

/* GAS PLANT J-T & IMPELLER EROSION MODULE */
const jtState = {
  dp: 25,
  months: 1,
  coldnight: false,
  heavywell: false,
  heater: false
};

/* Build continuous animateMotion droplets inside #svg-droplets and falling drops inside #svg-falling-drops */
(function initJTParticles() {
  const dropletsGroup = document.getElementById('svg-droplets');
  const suctionPath = 'M 442 82 L 442 20 L 650 20 L 650 114';
  let dropsHTML = '';
  for (let i = 0; i < 12; i++) {
    const delay = (i * 0.19).toFixed(2);
    const r = (2.2 + (i % 3) * 0.8).toFixed(1);
    const fill = i % 3 === 0 ? '#1a365d' : '#2b6cb0';
    dropsHTML +=
      '<circle r="' + r + '" fill="' + fill + '" opacity="0.88">' +
        '<animateMotion path="' + suctionPath + '" dur="1.95s" begin="' + delay + 's" repeatCount="indefinite"/>' +
      '</circle>';
  }
  dropletsGroup.innerHTML = dropsHTML;

  const fallingGroup = document.getElementById('svg-falling-drops');
  let fallHTML = '';
  const xs = [402, 418, 435, 452, 468, 482];
  xs.forEach((x, idx) => {
    const delay = (idx * 0.25).toFixed(2);
    fallHTML +=
      '<circle cx="' + x + '" cy="98" r="2.6" fill="#2b6cb0" opacity="0.8">' +
        '<animate attributeName="cy" values="98;182" dur="0.9s" begin="' + delay + 's" repeatCount="indefinite"/>' +
        '<animate attributeName="opacity" values="0.9;0.1" dur="0.9s" begin="' + delay + 's" repeatCount="indefinite"/>' +
      '</circle>';
  });
  fallingGroup.innerHTML = fallHTML;
})();

function recalcJT() {
  const dp = jtState.dp;
  const months = jtState.months;
  const pDown = Math.max(5, 60 - dp);
  const upDewPt = 38.0 + (jtState.heavywell ? 4.0 : 0.0);
  const downDewPt = (38.0 - 0.32 * dp) + (jtState.heavywell ? 4.0 : 0.0);
  const jtCooling = 0.4 * dp;
  const tInEffective = 45.0 + (jtState.heater ? 15.0 : 0.0) - (jtState.coldnight ? 6.0 : 0.0);
  const tDown = tInEffective - jtCooling;
  const margin = tDown - downDewPt;

  let meshStatus = "Normal";
  let meshClass = "good";
  let flooded = false;
  if (margin < 0) {
    meshStatus = "Flooded";
    meshClass = "bad";
    flooded = true;
  } else if (margin < 2) {
    meshStatus = "At Risk";
    meshClass = "warn";
  }

  let erosionPct = 0;
  if (flooded && months > 0) {
    const severity = Math.min(1.5, 1.0 + Math.abs(margin) / 15.0);
    erosionPct = Math.min(45.0, months * 3.2 * severity);
  }
  const healthPct = Math.max(55.0, 100.0 - erosionPct);
  const compEff = Math.max(45.0, 84.0 - erosionPct);
  const effClass = compEff >= 80 ? "good" : (compEff >= 65 ? "warn" : "bad");

  document.getElementById('jt-dp-disp').textContent = dp + ' bar';
  document.getElementById('jt-months-disp').textContent = months + ' mo';

  document.getElementById('svg-up-dp').textContent = 'Dew Pt: ' + upDewPt.toFixed(1) + '°C';
  document.getElementById('svg-dp-drop').textContent = '-' + dp + ' bar (J-T)';
  document.getElementById('svg-sep-in').textContent = pDown + ' bar, ' + tDown.toFixed(1) + '°C';
  document.getElementById('svg-down-dp').textContent = 'Dew Pt: ' + downDewPt.toFixed(1) + '°C';
  document.getElementById('svg-tc').textContent = 'TC: ' + tDown.toFixed(1) + '°C (' + (flooded ? 'LOW / TWO-PHASE' : 'OK') + ')';
  document.getElementById('svg-tc').setAttribute('fill', flooded ? '#c53030' : '#22543d');

  // Pipe & cold pulse styling
  const coldPipe = document.getElementById('svg-cold-pipe');
  coldPipe.setAttribute('fill', flooded ? '#feb2b2' : 'url(#pipeColdGrad)');
  const coldPulse = document.getElementById('svg-cold-pulse');
  coldPulse.setAttribute('fill', flooded ? '#fc8181' : '#63b3ed');
  coldPulse.setAttribute('opacity', flooded ? '0.45' : '0.18');

  const suctPipe = document.getElementById('svg-suct-pipe');
  suctPipe.setAttribute('stroke', flooded ? '#feb2b2' : '#cbd5e0');
  const suctFlow = document.getElementById('svg-suct-flow');
  suctFlow.setAttribute('stroke', flooded ? '#c53030' : '#4a5568');

  // Mesh pad
  const mesh = document.getElementById('svg-mesh');
  mesh.setAttribute('fill', flooded ? '#e53e3e' : '#a0aec0');
  mesh.setAttribute('stroke', flooded ? '#742a2a' : '#4a5568');

  // Liquid pool level
  const liqPool = document.getElementById('svg-liq-pool');
  liqPool.setAttribute('d', flooded
    ? 'M 388 158 Q 442 152 497 158 L 497 204 A 34 34 0 0 1 388 204 Z'
    : 'M 388 192 Q 442 186 497 192 L 497 204 A 34 34 0 0 1 388 204 Z');

  // Overhead label & droplets visibility
  const carryLbl = document.getElementById('svg-carryover-lbl');
  carryLbl.textContent = flooded ? '⚠️ WET GAS / LIQUID CARRYOVER' : 'Dry Gas to Suction';
  carryLbl.setAttribute('fill', flooded ? '#c53030' : '#1a3a5c');

  const dropletsGroup = document.getElementById('svg-droplets');
  dropletsGroup.style.opacity = flooded ? '1' : '0.12';
  dropletsGroup.style.transition = 'opacity 0.3s';

  const fallingGroup = document.getElementById('svg-falling-drops');
  fallingGroup.style.opacity = flooded ? '1' : '0';
  fallingGroup.style.transition = 'opacity 0.3s';

  // Impeller color & vibration / sparks
  const rotor = document.getElementById('impeller-rotor');
  const paths = rotor.querySelectorAll('path');
  paths.forEach(p => {
    if (p.getAttribute('fill') !== '#f6ad55') {
      p.setAttribute('fill', compEff < 70 ? '#c53030' : '#2c5282');
    }
  });

  const housing = document.getElementById('comp-housing');
  if (erosionPct > 4) housing.classList.add('comp-vibrate');
  else housing.classList.remove('comp-vibrate');

  const sparksGroup = document.getElementById('svg-sparks');
  if (erosionPct > 4) {
    let sp = '';
    const sparkPts = [[625,102],[662,98],[672,128],[640,142],[618,132],[654,110]];
    sparkPts.forEach((pt, idx) => {
      sp += '<polygon class="erosion-spark" points="' + pt[0] + ',' + pt[1] + ' ' +
            (pt[0]+6) + ',' + (pt[1]-3) + ' ' + (pt[0]+5) + ',' + (pt[1]+4) + '" fill="#f6ad55" style="animation-delay:' + (idx*0.09).toFixed(2) + 's"/>';
    });
    sparksGroup.innerHTML = sp;
  } else {
    sparksGroup.innerHTML = '';
  }

  const impStatus = document.getElementById('svg-imp-status');
  impStatus.textContent = 'Impeller: ' + (erosionPct < 1 ? 'Intact (100%)' : 'Eroded (' + healthPct.toFixed(0) + '%)');
  impStatus.setAttribute('fill', healthPct > 90 ? '#22543d' : (healthPct > 75 ? '#c05621' : '#c53030'));

  // Key tiles
  const tileMargin = document.getElementById('tile-jt-margin');
  const tileMesh = document.getElementById('tile-jt-mesh');
  const tileEff = document.getElementById('tile-jt-eff');
  tileMargin.className = 'key-tile ' + (margin >= 3 ? 'good' : (margin >= 0 ? 'warn' : 'bad'));
  tileMesh.className = 'key-tile ' + meshClass;
  tileEff.className = 'key-tile ' + effClass;

  document.getElementById('res-jt-margin').textContent = (margin >= 0 ? '+' : '') + margin.toFixed(1) + ' °C';
  document.getElementById('res-jt-mesh').textContent = meshStatus;
  document.getElementById('res-jt-eff').textContent = compEff.toFixed(1) + '%';

  document.getElementById('jt-out').innerHTML =
    '<div class="line"><span class="label">Upstream pressure / temp</span><span class="value">60 bar, 45.0 °C (Dew Pt ' + upDewPt.toFixed(1) + ' °C)</span></div>' +
    '<div class="line"><span class="label">J-T pressure drop ΔP</span><span class="value">-' + dp + ' bar → ' + pDown + ' bar</span></div>' +
    '<div class="line"><span class="label">J-T cooling (μ_JT = 0.4 °C/bar)</span><span class="value">-' + jtCooling.toFixed(1) + ' °C</span></div>' +
    '<div class="line"><span class="label">Post-valve temperature</span><span class="value"><strong>' + tDown.toFixed(1) + ' °C</strong></span></div>' +
    '<div class="line"><span class="label">Downstream dew point at ' + pDown + ' bar</span><span class="value">' + downDewPt.toFixed(1) + ' °C</span></div>' +
    '<div class="line"><span class="label">Superheat / dew-point margin</span><span class="value"><strong>' + (margin >= 0 ? '+' : '') + margin.toFixed(1) + ' °C</strong></span></div>' +
    '<div class="line"><span class="label">Exposure duration</span><span class="value">' + months + ' month(s)</span></div>' +
    '<div class="line"><span class="label">Impeller health / erosion</span><span class="value">' + healthPct.toFixed(1) + '% / -' + erosionPct.toFixed(1) + '%</span></div>' +
    '<div class="line"><span class="label">Compressor efficiency</span><span class="value">84.0% → ' + compEff.toFixed(1) + '%</span></div>';

  const v = document.getElementById('jt-verdict');
  if (flooded) {
    v.className = 'verdict bad';
    v.textContent = '⚠️ TWO-PHASE CARRYOVER: Margin is ' + margin.toFixed(1) + ' °C (below dew point). Mesh pad flooded; liquid droplets entering compressor suction for ' + months + ' month(s), eroding impeller to ' + healthPct.toFixed(0) + '% and dropping efficiency to ' + compEff.toFixed(1) + '%.';
  } else if (margin < 2) {
    v.className = 'verdict warn';
    v.textContent = '⚠️ MARGINAL SUPERHEAT: Only ' + margin.toFixed(1) + ' °C above dew point. A cold night (-6 °C) or heavier well (+4 °C dew pt) will trigger two-phase carryover.';
  } else {
    v.className = 'verdict ok';
    v.textContent = 'OK: Superheat margin is ' + margin.toFixed(1) + ' °C above downstream dew point. Separator operating dry; impeller intact at ' + healthPct.toFixed(0) + '%.';
  }

  updateDashboard();
}

/* PINCH MODULE */
const KUWAIT = {
  hot: [
    {name:'Tower top vap',  ts:101, tt:40,  cp:40.77/(101-40)},
    {name:'Residue',        ts:349, tt:82,  cp:94.46/(349-82)},
    {name:'Top pump-around',ts:145, tt:62,  cp:38.54/(145-62)},
    {name:'Kerosene',       ts:167, tt:40,  cp:3.88/(167-40)},
    {name:'HGO pump-around',ts:320, tt:221, cp:13.19/(320-221)},
    {name:'HGO',            ts:305, tt:60,  cp:8.68/(305-60)},
    {name:'LGO pump-around',ts:241, tt:182, cp:15.47/(241-182)},
    {name:'LGO',            ts:226, tt:60,  cp:21.24/(226-60)}
  ],
  cold: [
    {name:'Crude HEN1',  ts:27,  tt:128, cp:58.60/(128-27)},
    {name:'Crude HEN2',  ts:123, tt:226, cp:75.07/(226-123)},
    {name:'Crude HEN3',  ts:226, tt:265, cp:26.94/(265-226)},
    {name:'Crude furnace',ts:265,tt:365, cp:93.06/(365-265)}
  ],
  dtmin: 12.5,
  currentFurnace: 93.06,
  currentCooling: 75.5
};

const pinchState = {
  hot: JSON.parse(JSON.stringify(KUWAIT.hot)),
  cold: JSON.parse(JSON.stringify(KUWAIT.cold)),
  dtmin: KUWAIT.dtmin,
  currentFurnace: KUWAIT.currentFurnace,
  currentCooling: KUWAIT.currentCooling,
  syncBasis: false
};

function computePTA(hot, cold, dtmin) {
  const dH = dtmin / 2;
  const hotSegs = hot.map(s => ({tLow: Math.min(s.ts,s.tt)-dH, tHigh: Math.max(s.ts,s.tt)-dH, cp: s.cp}));
  const coldSegs = cold.map(s => ({tLow: Math.min(s.ts,s.tt)+dH, tHigh: Math.max(s.ts,s.tt)+dH, cp: s.cp}));
  const allTemps = [...new Set([...hotSegs.flatMap(s=>[s.tLow,s.tHigh]), ...coldSegs.flatMap(s=>[s.tLow,s.tHigh])])].sort((a,b)=>a-b);
  const n = allTemps.length - 1;
  const intervals = [];
  for (let i=0;i<n;i++) {
    const tLow = allTemps[i], tHigh = allTemps[i+1];
    let cpHot = 0, cpCold = 0;
    hotSegs.forEach(s => { if (s.tLow <= tLow+1e-9 && s.tHigh >= tHigh-1e-9) cpHot += s.cp; });
    coldSegs.forEach(s => { if (s.tLow <= tLow+1e-9 && s.tHigh >= tHigh-1e-9) cpCold += s.cp; });
    intervals.push({tLow, tHigh, dT: tHigh-tLow, cpHot, cpCold, dH: (tHigh-tLow)*(cpHot-cpCold)});
  }
  const cascade = [0];
  let acc = 0;
  for (let k=0;k<n;k++) { acc += intervals[n-1-k].dH; cascade.push(acc); }
  const minC = Math.min(...cascade);
  const qh = Math.max(0, -minC);
  const shifted = cascade.map(v => v + qh);
  const qc = shifted[n];
  const pinchK = cascade.indexOf(minC);
  const pinchT_shifted = allTemps[n - pinchK];
  const hasPinch = qh > 1e-9;
  return {hotSegs, coldSegs, allTemps, intervals, cascade, shiftedCascade: shifted, qhmin: qh, qcmin: qc, pinchT_shifted, pinchK, hasPinch, n};
}

function renderPinchTables() {
  document.getElementById('hot-tbody').innerHTML = pinchState.hot.map((s,i) =>
    '<tr class="hot-row">' +
      '<td><input value="' + s.name + '" data-type="hot" data-i="' + i + '" data-f="name"></td>' +
      '<td><input type="number" value="' + s.ts + '" data-type="hot" data-i="' + i + '" data-f="ts"></td>' +
      '<td><input type="number" value="' + s.tt + '" data-type="hot" data-i="' + i + '" data-f="tt"></td>' +
      '<td><input type="number" step="0.0001" value="' + s.cp.toFixed(4) + '" data-type="hot" data-i="' + i + '" data-f="cp"></td>' +
      '<td>' + Math.abs(s.cp*(s.ts-s.tt)).toFixed(2) + '</td>' +
    '</tr>').join('');
  document.getElementById('cold-tbody').innerHTML = pinchState.cold.map((s,i) =>
    '<tr class="cold-row">' +
      '<td><input value="' + s.name + '" data-type="cold" data-i="' + i + '" data-f="name"></td>' +
      '<td><input type="number" value="' + s.ts + '" data-type="cold" data-i="' + i + '" data-f="ts"></td>' +
      '<td><input type="number" value="' + s.tt + '" data-type="cold" data-i="' + i + '" data-f="tt"></td>' +
      '<td><input type="number" step="0.0001" value="' + s.cp.toFixed(4) + '" data-type="cold" data-i="' + i + '" data-f="cp"></td>' +
      '<td>' + Math.abs(s.cp*(s.ts-s.tt)).toFixed(2) + '</td>' +
    '</tr>').join('');
  document.querySelectorAll('table.stream input').forEach(inp => {
    inp.addEventListener('input', e => {
      const {type,i,f} = e.target.dataset;
      pinchState[type][+i][f] = (f === 'name') ? e.target.value : (parseFloat(e.target.value) || 0);
      renderPinchTables(); recalcPinch();
    });
  });
}

function renderPinchTargeting(pta) {
  document.getElementById('res-qhmin').textContent = pta.qhmin.toFixed(2) + ' MW';
  document.getElementById('res-qcmin').textContent = pta.qcmin.toFixed(2) + ' MW';
  const savings = pinchState.currentFurnace - pta.qhmin;
  document.getElementById('res-savings').textContent = savings.toFixed(2) + ' MW';
  const savingsPct = 100 * savings / Math.max(pinchState.currentFurnace, 1);
  let html = '<div class="line"><span class="label">ΔTmin</span><span class="value">' + pinchState.dtmin.toFixed(1) + ' °C</span></div>';
  if (pta.hasPinch) {
    html += '<div class="line"><span class="label">Pinch (hot side)</span><span class="value">' + (pta.pinchT_shifted + pinchState.dtmin/2).toFixed(1) + ' °C</span></div>';
    html += '<div class="line"><span class="label">Pinch (cold side)</span><span class="value">' + (pta.pinchT_shifted - pinchState.dtmin/2).toFixed(1) + ' °C</span></div>';
  }
  html += '<div class="line"><span class="label">Current furnace duty</span><span class="value">' + pinchState.currentFurnace.toFixed(2) + ' MW</span></div>';
  html += '<div class="line"><span class="label">Pinch target Q<sub>H,min</sub></span><span class="value">' + pta.qhmin.toFixed(2) + ' MW</span></div>';
  html += '<div class="line"><span class="label">Savings potential</span><span class="value"><strong>' + savings.toFixed(2) + ' MW (' + savingsPct.toFixed(1) + '%)</strong></span></div>';
  html += '<div class="line"><span class="label">Current cooling duty</span><span class="value">' + pinchState.currentCooling.toFixed(2) + ' MW</span></div>';
  html += '<div class="line"><span class="label">Cooling savings potential</span><span class="value">' + (pinchState.currentCooling - pta.qcmin).toFixed(2) + ' MW</span></div>';
  document.getElementById('streams-out').innerHTML = html;
  const v = document.getElementById('streams-verdict');
  if (savings > 15) {
    v.className = 'verdict ok';
    v.textContent = 'Large opportunity: ' + savings.toFixed(1) + ' MW (' + savingsPct.toFixed(0) + '%) of fired-heater duty recoverable.';
  } else if (savings > 5) {
    v.className = 'verdict warn';
    v.textContent = 'Moderate opportunity: ' + savings.toFixed(1) + ' MW.';
  } else {
    v.className = 'verdict bad';
    v.textContent = 'Small opportunity: ' + savings.toFixed(1) + ' MW.';
  }
}

function renderPTA(pta) {
  const tbody = document.getElementById('pta-tbody');
  const n = pta.n;
  let html = '<tr><td colspan="2" style="color:#888;font-style:italic;">above ' + pta.allTemps[n].toFixed(1) + ' °C</td><td>—</td><td>—</td><td>—</td><td>—</td><td>' + pta.cascade[0].toFixed(2) + '</td><td><strong>' + pta.shiftedCascade[0].toFixed(2) + '</strong></td></tr>';
  for (let k=0;k<n;k++) {
    const iv = pta.intervals[n-1-k];
    const isPinch = (k+1) === pta.pinchK;
    html += '<tr class="' + (isPinch ? 'pta-pinch' : '') + '">' +
      '<td>' + iv.tLow.toFixed(1) + '</td><td>' + iv.tHigh.toFixed(1) + '</td><td>' + iv.dT.toFixed(1) + '</td>' +
      '<td>' + iv.cpHot.toFixed(3) + '</td><td>' + iv.cpCold.toFixed(3) + '</td><td>' + iv.dH.toFixed(2) + '</td>' +
      '<td>' + pta.cascade[k+1].toFixed(2) + '</td><td><strong>' + pta.shiftedCascade[k+1].toFixed(2) + '</strong></td>' +
    '</tr>';
  }
  tbody.innerHTML = html;
  document.getElementById('pta-out').innerHTML =
    '<div class="line"><span class="label">Q<sub>H,min</sub></span><span class="value">' + pta.qhmin.toFixed(2) + ' MW</span></div>' +
    '<div class="line"><span class="label">Q<sub>C,min</sub></span><span class="value">' + pta.qcmin.toFixed(2) + ' MW</span></div>' +
    '<div class="line"><span class="label">Pinch (shifted)</span><span class="value">' + pta.pinchT_shifted.toFixed(1) + ' °C</span></div>' +
    '<div class="line"><span class="label">Most negative cascade</span><span class="value">' + Math.min(...pta.cascade).toFixed(2) + ' MW</span></div>';
}

function composite(streams, type) {
  const temps = [...new Set(streams.flatMap(s => [s.ts, s.tt]))];
  const sorted = type === 'hot' ? temps.slice().sort((a,b)=>b-a) : temps.slice().sort((a,b)=>a-b);
  const pts = [{H:0, T:sorted[0]}];
  let H = 0;
  for (let i=0;i<sorted.length-1;i++) {
    const t1 = sorted[i], t2 = sorted[i+1];
    const tLo = Math.min(t1,t2), tHi = Math.max(t1,t2);
    let cp = 0;
    streams.forEach(s => { if (Math.min(s.ts,s.tt) <= tLo+1e-9 && Math.max(s.ts,s.tt) >= tHi-1e-9) cp += s.cp; });
    H += cp * (tHi - tLo);
    pts.push({H, T:t2});
  }
  return pts;
}

function findH(pts, T) {
  for (let i=0;i<pts.length-1;i++) {
    const a = pts[i], b = pts[i+1];
    const tL = Math.min(a.T,b.T), tH = Math.max(a.T,b.T);
    if (tH-tL > 1e-9 && T >= tL-1e-9 && T <= tH+1e-9) return a.H + ((T-a.T)/(b.T-a.T))*(b.H-a.H);
  }
  return null;
}

function drawComposite(pta) {
  const W = 720, H = 420, m = {l:60,r:20,t:20,b:50};
  const pw = W-m.l-m.r, ph = H-m.t-m.b;
  const hotPts = composite(pinchState.hot, 'hot');
  const coldPts = composite(pinchState.cold, 'cold').map(p => ({H:p.H, T:p.T+pinchState.dtmin}));
  let shift = 0;
  if (pta.hasPinch) {
    const pT = pta.pinchT_shifted + pinchState.dtmin/2;
    const hH = findH(hotPts, pT), hC = findH(coldPts, pT);
    if (hH !== null && hC !== null) shift = hH - hC;
  }
  const coldPlot = coldPts.map(p => ({H:p.H+shift, T:p.T}));
  const allH = [...hotPts.map(p=>p.H), ...coldPlot.map(p=>p.H)];
  const allT = [...hotPts.map(p=>p.T), ...coldPlot.map(p=>p.T)];
  let xMin = Math.min(...allH), xMax = Math.max(...allH);
  let yMin = Math.min(...allT), yMax = Math.max(...allT);
  const xP = Math.max((xMax-xMin)*0.06, 3), yP = Math.max((yMax-yMin)*0.06, 3);
  xMin -= xP; xMax += xP; yMin -= yP; yMax += yP;
  const xS = x => m.l + (x-xMin)/(xMax-xMin)*pw;
  const yS = y => m.t + ph - (y-yMin)/(yMax-yMin)*ph;
  const path = pts => pts.map((p,i)=> (i===0?'M':'L') + ' ' + xS(p.H).toFixed(1) + ' ' + yS(p.T).toFixed(1)).join(' ');
  let grid = '';
  for (let i=0;i<=5;i++) {
    const y = m.t+(ph/5)*i, tv = yMax-((yMax-yMin)/5)*i;
    grid += '<line x1="' + m.l + '" y1="' + y + '" x2="' + (m.l+pw) + '" y2="' + y + '" stroke="#e2e8f0"/><text x="' + (m.l-6) + '" y="' + (y+3) + '" text-anchor="end" font-size="9" fill="#888">' + tv.toFixed(0) + '</text>';
    const x = m.l+(pw/5)*i, hv = xMin+((xMax-xMin)/5)*i;
    grid += '<line x1="' + x + '" y1="' + m.t + '" x2="' + x + '" y2="' + (m.t+ph) + '" stroke="#e2e8f0"/><text x="' + x + '" y="' + (m.t+ph+14) + '" text-anchor="middle" font-size="9" fill="#888">' + hv.toFixed(0) + '</text>';
  }
  let pinchSvg = '';
  if (pta.hasPinch) {
    const pT = pta.pinchT_shifted+pinchState.dtmin/2;
    const hH = findH(hotPts, pT);
    if (hH !== null) {
      const px = xS(hH), py = yS(pT);
      pinchSvg = '<circle cx="' + px + '" cy="' + py + '" r="6" fill="#ed8936" stroke="#fff" stroke-width="2"/>' +
        '<text x="' + (px+9) + '" y="' + (py-6) + '" font-size="10" fill="#c05621" font-weight="bold">Pinch ' + pT.toFixed(0) + '°C</text>';
    }
  }
  document.getElementById('composite-plot').innerHTML =
    '<svg viewBox="0 0 ' + W + ' ' + H + '">' +
      '<rect x="' + m.l + '" y="' + m.t + '" width="' + pw + '" height="' + ph + '" fill="#fafafa" stroke="#cbd5e0"/>' +
      grid +
      '<path d="' + path(hotPts) + '" stroke="#c53030" stroke-width="2.5" fill="none"/>' +
      '<path d="' + path(coldPlot) + '" stroke="#2b6cb0" stroke-width="2.5" fill="none"/>' +
      pinchSvg +
      '<text x="' + (m.l+pw/2) + '" y="' + (H-8) + '" text-anchor="middle" font-size="11" font-weight="600" fill="#444">Cumulative enthalpy (MW)</text>' +
      '<text x="14" y="' + (m.t+ph/2) + '" text-anchor="middle" transform="rotate(-90 14 ' + (m.t+ph/2) + ')" font-size="11" font-weight="600" fill="#444">Temperature (°C)</text>' +
    '</svg>';
  document.getElementById('composite-out').innerHTML =
    '<div class="line"><span class="label">Q<sub>H,min</sub></span><span class="value">' + pta.qhmin.toFixed(2) + ' MW</span></div>' +
    '<div class="line"><span class="label">Q<sub>C,min</sub></span><span class="value">' + pta.qcmin.toFixed(2) + ' MW</span></div>' +
    '<div class="line"><span class="label">Pinch (hot/cold)</span><span class="value">' + (pta.pinchT_shifted+pinchState.dtmin/2).toFixed(1) + ' / ' + (pta.pinchT_shifted-pinchState.dtmin/2).toFixed(1) + ' °C</span></div>';
}

function drawGCC(pta) {
  const W = 720, H = 420, m = {l:65,r:20,t:20,b:50};
  const pw = W-m.l-m.r, ph = H-m.t-m.b;
  const pts = [];
  for (let k=0;k<=pta.n;k++) pts.push({x: pta.shiftedCascade[k], y: pta.allTemps[pta.n-k]});
  let xMin = Math.min(0,...pts.map(p=>p.x)), xMax = Math.max(...pts.map(p=>p.x),1);
  let yMin = Math.min(...pts.map(p=>p.y)), yMax = Math.max(...pts.map(p=>p.y));
  const xP = Math.max((xMax-xMin)*0.08, 2), yP = Math.max((yMax-yMin)*0.06, 3);
  xMin -= xP; xMax += xP; yMin -= yP; yMax += yP;
  const xS = x => m.l+(x-xMin)/(xMax-xMin)*pw, yS = y => m.t+ph-(y-yMin)/(yMax-yMin)*ph;
  const pathD = pts.map((p,i)=> (i===0?'M':'L') + ' ' + xS(p.x).toFixed(1) + ' ' + yS(p.y).toFixed(1)).join(' ');
  const zeroX = xS(0);
  const topY = yS(pts[0].y), botY = yS(pts[pts.length-1].y);
  const bars = '<line x1="' + xS(0) + '" y1="' + topY + '" x2="' + xS(pts[0].x) + '" y2="' + topY + '" stroke="#c53030" stroke-width="4"/>' +
    '<text x="' + ((xS(0)+xS(pts[0].x))/2) + '" y="' + (topY-6) + '" text-anchor="middle" font-size="10" fill="#c53030" font-weight="bold">QH,min=' + pta.qhmin.toFixed(1) + '</text>' +
    '<line x1="' + xS(0) + '" y1="' + botY + '" x2="' + xS(pts[pts.length-1].x) + '" y2="' + botY + '" stroke="#2b6cb0" stroke-width="4"/>' +
    '<text x="' + ((xS(0)+xS(pts[pts.length-1].x))/2) + '" y="' + (botY+14) + '" text-anchor="middle" font-size="10" fill="#2b6cb0" font-weight="bold">QC,min=' + pta.qcmin.toFixed(1) + '</text>';
  let pinchSvg = '';
  if (pta.hasPinch) {
    const py = yS(pta.pinchT_shifted);
    pinchSvg = '<circle cx="' + zeroX + '" cy="' + py + '" r="5" fill="#ed8936" stroke="#fff" stroke-width="2"/>' +
      '<text x="' + (zeroX+8) + '" y="' + (py+3) + '" font-size="10" fill="#c05621" font-weight="bold">Pinch ' + pta.pinchT_shifted.toFixed(0) + '°C</text>';
  }
  let grid = '';
  for (let i=0;i<=5;i++) {
    const y = m.t+(ph/5)*i, tv = yMax-((yMax-yMin)/5)*i;
    grid += '<line x1="' + m.l + '" y1="' + y + '" x2="' + (m.l+pw) + '" y2="' + y + '" stroke="#e2e8f0"/><text x="' + (m.l-6) + '" y="' + (y+3) + '" text-anchor="end" font-size="9" fill="#888">' + tv.toFixed(0) + '</text>';
  }
  document.getElementById('gcc-plot').innerHTML =
    '<svg viewBox="0 0 ' + W + ' ' + H + '">' +
      '<rect x="' + m.l + '" y="' + m.t + '" width="' + pw + '" height="' + ph + '" fill="#fafafa" stroke="#cbd5e0"/>' +
      grid +
      '<line x1="' + zeroX + '" y1="' + m.t + '" x2="' + zeroX + '" y2="' + (m.t+ph) + '" stroke="#a0aec0" stroke-dasharray="3,3"/>' +
      bars +
      '<path d="' + pathD + '" stroke="#4a5568" stroke-width="2.5" fill="none"/>' +
      pinchSvg +
      '<text x="' + (m.l+pw/2) + '" y="' + (H-8) + '" text-anchor="middle" font-size="11" font-weight="600" fill="#444">Net heat flow (MW)</text>' +
      '<text x="14" y="' + (m.t+ph/2) + '" text-anchor="middle" transform="rotate(-90 14 ' + (m.t+ph/2) + ')" font-size="11" font-weight="600" fill="#444">Shifted temperature (°C)</text>' +
    '</svg>';
  document.getElementById('gcc-out').innerHTML =
    '<div class="line"><span class="label">QH,min (top)</span><span class="value">' + pta.qhmin.toFixed(2) + ' MW</span></div>' +
    '<div class="line"><span class="label">QC,min (bottom)</span><span class="value">' + pta.qcmin.toFixed(2) + ' MW</span></div>' +
    '<div class="line"><span class="label">Pinch shifted T</span><span class="value">' + pta.pinchT_shifted.toFixed(1) + ' °C</span></div>';
}

function renderViolations(pta) {
  const X = parseFloat(document.getElementById('violA').value);
  document.getElementById('viol-disp').textContent = X.toFixed(1) + ' MW';
  const qh = pta.qhmin + X;
  const qc = pta.qcmin + X;
  document.getElementById('viol-out').innerHTML =
    '<div class="line"><span class="label">Baseline QH,min / QC,min</span><span class="value">' + pta.qhmin.toFixed(2) + ' / ' + pta.qcmin.toFixed(2) + ' MW</span></div>' +
    '<div class="line"><span class="label">With ' + X.toFixed(1) + ' MW crossing pinch — QH,min</span><span class="value"><strong>' + qh.toFixed(2) + ' MW</strong></span></div>' +
    '<div class="line"><span class="label">With ' + X.toFixed(1) + ' MW crossing pinch — QC,min</span><span class="value"><strong>' + qc.toFixed(2) + ' MW</strong></span></div>' +
    '<div class="line"><span class="label">Total utility penalty</span><span class="value">' + (2*X).toFixed(2) + ' MW</span></div>';
  const v = document.getElementById('viol-verdict');
  if (X < 0.1) { v.className = 'verdict ok'; v.textContent = 'No violation — minimum utility target achieved.'; }
  else { v.className = 'verdict bad'; v.textContent = X.toFixed(1) + ' MW crossing pinch burns 2× that in extra utilities (' + (2*X).toFixed(1) + ' MW).'; }
}

const PINCH_SCENARIOS = [
  {id:'kuwait', name:'DEFAULT — Kuwait Refinery CDU (ΔTmin 12.5)', desc:'Alhajri et al. (2021). ΔTmin = 12.5 °C. Target: 68.07 MW vs 93.06 MW current furnace.', data: KUWAIT},
  {id:'kuwait20', name:'Kuwait Refinery — ΔTmin 20 °C', desc:'Alhajri et al. (2021), Table 1: QH,min = 75.41 MW, QC,min = 58.00 MW, 19.0% saving.', data: Object.assign({}, KUWAIT, {dtmin: 20})},
  {id:'kuwait25', name:'Kuwait Refinery — ΔTmin 25 °C', desc:'Alhajri et al. (2021), Table 1: QH,min = 78.98 MW, QC,min = 61.57 MW, 15.1% saving.', data: Object.assign({}, KUWAIT, {dtmin: 25})},
  {id:'kuwait30', name:'Kuwait Refinery — ΔTmin 30 °C', desc:'Alhajri et al. (2021), Table 1: QH,min = 81.87 MW, QC,min = 64.45 MW, 12.0% saving.', data: Object.assign({}, KUWAIT, {dtmin: 30})},
  {id:'kaduna', name:'Kaduna Refinery CDU', desc:'ΔTmin = 15 °C. Target: 57.65 MW hot, 2.64 MW cold.', data: {
    hot: [{name:'H1', ts:350, tt:200, cp:0.25}, {name:'H2', ts:280, tt:150, cp:0.40}, {name:'H3', ts:200, tt:80, cp:0.35}],
    cold: [{name:'C1', ts:25, tt:120, cp:0.50}, {name:'C2', ts:80, tt:200, cp:0.40}],
    dtmin: 15, currentFurnace: 65, currentCooling: 45
  }},
  {id:'simple', name:'Simple 4-stream example', desc:'Classic Linnhoff example. ΔTmin = 20 °C.', data: {
    hot: [{name:'H1', ts:180, tt:60, cp:0.5}, {name:'H2', ts:120, tt:40, cp:0.8}],
    cold: [{name:'C1', ts:20, tt:150, cp:0.6}, {name:'C2', ts:50, tt:180, cp:0.4}],
    dtmin: 20, currentFurnace: 80, currentCooling: 60
  }},
  {id:'threshold', name:'Threshold problem (no pinch)', desc:'QH,min = 0.', data: {
    hot: [{name:'H1', ts:200, tt:120, cp:1.5}],
    cold: [{name:'C1', ts:40, tt:150, cp:1.0}],
    dtmin: 20, currentFurnace: 30, currentCooling: 20
  }}
];

function loadPinchScenario(id) {
  const sc = PINCH_SCENARIOS.find(s => s.id === id);
  pinchState.hot = JSON.parse(JSON.stringify(sc.data.hot));
  pinchState.cold = JSON.parse(JSON.stringify(sc.data.cold));
  pinchState.dtmin = sc.data.dtmin;
  pinchState.currentFurnace = sc.data.currentFurnace;
  pinchState.currentCooling = sc.data.currentCooling;
  document.getElementById('dtmin').value = pinchState.dtmin;
  document.getElementById('dtmin-disp').textContent = pinchState.dtmin;
  document.getElementById('currentFurnace').value = pinchState.currentFurnace;
  document.getElementById('currentCooling').value = pinchState.currentCooling;
  document.getElementById('scenario-desc').textContent = sc.desc;
  document.querySelectorAll('#scenario-buttons .scenario-btn').forEach(b => b.classList.toggle('active', b.dataset.id === id));
  renderPinchTables(); recalcPinch();
}

function recalcPinch() {
  if (pinchState.syncBasis) {
    const s = parseFloat(document.getElementById('s_raw').value) || 0;
    const bias = parseFloat(document.getElementById('s_bias').value) || 1;
    const comp = parseFloat(document.getElementById('s_comp').value) || 1;
    const applyBias = document.getElementById('s_apply_bias').checked;
    const applyComp = document.getElementById('s_apply_comp').checked;
    let Q = s;
    if (applyBias) Q *= bias;
    if (applyComp) Q *= comp;
    const hv = document.querySelector('input[name="s_hv"]:checked').value;
    const ref = document.querySelector('input[name="s_ref"]:checked').value;
    Q *= (hv === 'HHV' ? 1.11 : 1.00);
    Q *= (ref === '0' ? 1.055 : 1.00);
    pinchState.currentFurnace = Q;
    document.getElementById('currentFurnace').value = Q.toFixed(2);
  }
  const pta = computePTA(pinchState.hot, pinchState.cold, pinchState.dtmin);
  renderPinchTargeting(pta);
  renderPTA(pta);
  drawComposite(pta);
  drawGCC(pta);
  renderViolations(pta);
  updateDashboard();
}

/* CHP MODULE */
const chpState = {
  fuelIn: 1000, etaE: 0.20, etaTh: 0.45, etaGrid: 0.55, etaBoiler: 0.90,
  heatFrac: 1.00, hours: 8000, priceFuel: 0.025, priceElec: 0.120,
  lim: {noheat:false, lowratio:false, seasonal:false, distance:false, goodgrid:false, oldchp:false}
};

function computeCHP(inputs, lim) {
  let etaE = inputs.etaE, etaTh = inputs.etaTh, etaGrid = inputs.etaGrid, heatFrac = inputs.heatFrac;
  if (lim.oldchp) { etaE = 0.25; etaTh = 0.55; }
  if (lim.goodgrid) { etaGrid = 0.60; }
  if (lim.noheat) { heatFrac = 0; }
  if (lim.lowratio) { heatFrac = 0.30; }
  const P = inputs.fuelIn * etaE;
  const Q = inputs.fuelIn * etaTh;
  const lossChp = inputs.fuelIn * (1 - etaE - etaTh);
  const distLoss = lim.distance ? 0.025 : 0;
  let qUsed;
  if (lim.seasonal) {
    const qDemandWinter = Q * heatFrac;
    const qDemandSummer = Q * heatFrac * 0.20;
    qUsed = 0.5 * Math.min(Q, qDemandWinter) + 0.5 * Math.min(Q, qDemandSummer);
  } else {
    qUsed = Math.min(Q, Q * heatFrac);
  }
  qUsed = qUsed * (1 - distLoss);
  const qDumped = Q - qUsed;
  const qDemandEff = Q * heatFrac * (1 - distLoss);
  const F_grid = P / etaGrid;
  const F_boiler = qDemandEff / inputs.etaBoiler;
  const F_sep = F_grid + F_boiler;
  const qExtra = Math.max(0, qDemandEff - Q);
  const boilerFuel = qExtra / inputs.etaBoiler;
  const F_chpPath = inputs.fuelIn + boilerFuel;
  const PES = F_sep > 0 ? (1 - F_chpPath / F_sep) : 0;
  const etaTotal = (P + qUsed) / inputs.fuelIn;
  const ratio = etaTh > 0 ? etaE / etaTh : 0;
  const costCHP = F_chpPath * inputs.hours * inputs.priceFuel;
  const costSep = P * inputs.hours * inputs.priceElec + qDemandEff * inputs.hours / inputs.etaBoiler * inputs.priceFuel;
  const savings = costSep - costCHP;
  return {P, Q, lossChp, qUsed, qDumped, qExtra, F_grid, F_boiler, F_sep, F_chpPath, PES, etaTotal, ratio, costCHP, costSep, savings, etaE, etaTh, etaGrid};
}

function renderCHPEfficiency() {
  const r = computeCHP(chpState, {});
  document.getElementById('res-pes').textContent = (r.PES * 100).toFixed(1) + '%';
  document.getElementById('res-P').textContent = r.P.toFixed(0) + ' kW';
  document.getElementById('res-Q').textContent = r.Q.toFixed(0) + ' kW';
  document.getElementById('eff-out').innerHTML =
    '<div class="line"><span class="label">PES (all heat used)</span><span class="value">' + (r.PES*100).toFixed(1) + '%</span></div>' +
    '<div class="line"><span class="label">η_elec × fuel = power output</span><span class="value">' + r.P.toFixed(0) + ' kW</span></div>' +
    '<div class="line"><span class="label">η_thermal × fuel = heat output</span><span class="value">' + r.Q.toFixed(0) + ' kW</span></div>' +
    '<div class="line"><span class="label">η_total</span><span class="value">' + (r.etaTotal*100).toFixed(1) + '%</span></div>' +
    '<div class="line"><span class="label">Exhaust / radiation loss</span><span class="value">' + r.lossChp.toFixed(0) + ' kW</span></div>' +
    '<div class="line"><span class="label">Fuel for same power (grid)</span><span class="value">' + r.F_grid.toFixed(0) + ' kW</span></div>' +
    '<div class="line"><span class="label">Fuel for same heat (boiler)</span><span class="value">' + r.F_boiler.toFixed(0) + ' kW</span></div>' +
    '<div class="line"><span class="label">Total primary fuel, separate</span><span class="value">' + r.F_sep.toFixed(0) + ' kW</span></div>' +
    '<div class="line"><span class="label">Primary fuel, CHP path</span><span class="value">' + r.F_chpPath.toFixed(0) + ' kW</span></div>';
  const v = document.getElementById('eff-verdict');
  const tile = document.getElementById('tile-pes');
  if (r.PES >= 0.10) {
    v.className = 'verdict ok';
    v.textContent = 'PES ' + (r.PES*100).toFixed(1) + '% — qualifies as high-efficiency cogeneration.';
    tile.className = 'key-tile good';
  } else if (r.PES >= 0) {
    v.className = 'verdict warn';
    v.textContent = 'PES ' + (r.PES*100).toFixed(1) + '% — positive but below 10%.';
    tile.className = 'key-tile warn';
  } else {
    v.className = 'verdict bad';
    v.textContent = 'PES ' + (r.PES*100).toFixed(1) + '% — NEGATIVE.';
    tile.className = 'key-tile bad';
  }
  const sum = chpState.etaE + chpState.etaTh;
  const sw = document.getElementById('sum-warning');
  if (sum > 0.95) sw.innerHTML = '<span style="color:#c53030; font-weight:600;">⚠ η_e + η_th = ' + sum.toFixed(2) + ' — physically unrealistic.</span>';
  else sw.innerHTML = '<span style="color:#38a169;">η_e + η_th = ' + sum.toFixed(2) + ' — realistic.</span>';
  drawFlow(r);
}

function drawFlow(r) {
  const W = 700, H = 220, pad = 30;
  const maxF = Math.max(r.F_sep, r.F_chpPath);
  const scale = (W - 2*pad) / maxF;
  const y1 = 60, y2 = 160, barH = 30;
  const sep_w = r.F_sep * scale, chp_w = r.F_chpPath * scale;
  document.getElementById('flow-chart').innerHTML =
    '<svg viewBox="0 0 ' + W + ' ' + H + '">' +
      '<text x="' + pad + '" y="20" font-size="12" font-weight="600" fill="#444">Primary energy required for same P and Q</text>' +
      '<text x="' + pad + '" y="' + (y1-8) + '" font-size="11" font-weight="600" fill="#2b6cb0">Separate path</text>' +
      '<rect x="' + pad + '" y="' + y1 + '" width="' + sep_w + '" height="' + barH + '" fill="#bee3f8" stroke="#2b6cb0"/>' +
      '<text x="' + (pad+6) + '" y="' + (y1+19) + '" font-size="11" fill="#1a3a5c">Fuel = ' + r.F_sep.toFixed(0) + ' kW</text>' +
      '<text x="' + pad + '" y="' + (y2-8) + '" font-size="11" font-weight="600" fill="#c53030">CHP path</text>' +
      '<rect x="' + pad + '" y="' + y2 + '" width="' + chp_w + '" height="' + barH + '" fill="#feb2b2" stroke="#c53030"/>' +
      '<text x="' + (pad+6) + '" y="' + (y2+19) + '" font-size="11" fill="#1a3a5c">Fuel = ' + r.F_chpPath.toFixed(0) + ' kW</text>' +
      '<text x="' + (pad + sep_w + 8) + '" y="' + (y2+19) + '" font-size="11" font-weight="600" fill="' + (r.PES >= 0 ? '#38a169' : '#c53030') + '">' +
        (r.PES >= 0 ? '↓' : '↑') + ' ' + Math.abs(r.F_sep - r.F_chpPath).toFixed(0) + ' kW' +
      '</text>' +
    '</svg>';
}

function renderCHPHeat() {
  const r = computeCHP(chpState, {});
  document.getElementById('res-heatPES').textContent = (r.PES * 100).toFixed(1) + '%';
  document.getElementById('res-heatUsed').textContent = r.qUsed.toFixed(0) + ' kW';
  document.getElementById('res-heatDumped').textContent = r.qDumped.toFixed(0) + ' kW';
  document.getElementById('heat-out').innerHTML =
    '<div class="line"><span class="label">CHP heat output Q</span><span class="value">' + r.Q.toFixed(0) + ' kW</span></div>' +
    '<div class="line"><span class="label">Site heat demand</span><span class="value">' + (r.Q * chpState.heatFrac).toFixed(0) + ' kW</span></div>' +
    '<div class="line"><span class="label">Heat usefully delivered</span><span class="value">' + r.qUsed.toFixed(0) + ' kW</span></div>' +
    '<div class="line"><span class="label">Heat wasted (dumped)</span><span class="value">' + r.qDumped.toFixed(0) + ' kW</span></div>' +
    '<div class="line"><span class="label">Extra heat from boiler</span><span class="value">' + r.qExtra.toFixed(0) + ' kW</span></div>' +
    '<div class="line"><span class="label">PES at this demand</span><span class="value"><strong>' + (r.PES*100).toFixed(1) + '%</strong></span></div>';
  const siteRatio = r.qUsed > 0 ? r.P / r.qUsed : Infinity;
  document.getElementById('ratio-out').innerHTML =
    '<div class="line"><span class="label">CHP power/heat ratio (η_e/η_th)</span><span class="value">' + r.ratio.toFixed(2) + '</span></div>' +
    '<div class="line"><span class="label">Site power/heat ratio (P / Q_used)</span><span class="value">' + (isFinite(siteRatio) ? siteRatio.toFixed(2) : '∞') + '</span></div>';
  const v = document.getElementById('heat-verdict');
  const tile = document.getElementById('tile-heatPES');
  if (r.PES >= 0.10) { v.className = 'verdict ok'; v.textContent = 'PES ' + (r.PES*100).toFixed(1) + '% — fully used heat.'; tile.className = 'key-tile good'; }
  else if (r.PES >= 0) { v.className = 'verdict warn'; v.textContent = 'PES ' + (r.PES*100).toFixed(1) + '% — marginal.'; tile.className = 'key-tile warn'; }
  else { v.className = 'verdict bad'; v.textContent = 'PES ' + (r.PES*100).toFixed(1) + '% — negative.'; tile.className = 'key-tile bad'; }
}

function renderCHPEconomics() {
  const r = computeCHP(chpState, {});
  const effPowerCost = chpState.fuelIn * chpState.hours * chpState.priceFuel / Math.max(r.P * chpState.hours, 1);
  document.getElementById('econ-out').innerHTML =
    '<div class="line"><span class="label">Annual fuel cost — CHP path</span><span class="value">$' + r.costCHP.toLocaleString('en',{maximumFractionDigits:0}) + '/y</span></div>' +
    '<div class="line"><span class="label">Annual cost — grid + boiler</span><span class="value">$' + r.costSep.toLocaleString('en',{maximumFractionDigits:0}) + '/y</span></div>' +
    '<div class="line" style="border-top:2px solid #cbd5e0; padding-top:5px; margin-top:4px;"><span class="label"><strong>Annual savings</strong></span><span class="value" style="color:' + (r.savings>=0?'#22543d':'#742a2a') + ';"><strong>$' + r.savings.toLocaleString('en',{maximumFractionDigits:0}) + '/y</strong></span></div>' +
    '<div class="line"><span class="label">Effective cost of power from CHP</span><span class="value">$' + effPowerCost.toFixed(4) + '/kWh</span></div>' +
    '<div class="line"><span class="label">Grid electricity price</span><span class="value">$' + chpState.priceElec.toFixed(3) + '/kWh</span></div>';
  const v = document.getElementById('econ-verdict');
  if (r.savings > 0) { v.className = 'verdict ok'; v.textContent = 'CHP saves $' + r.savings.toLocaleString('en',{maximumFractionDigits:0}) + '/y.'; }
  else { v.className = 'verdict bad'; v.textContent = 'CHP LOSES $' + Math.abs(r.savings).toLocaleString('en',{maximumFractionDigits:0}) + '/y.'; }
}

function renderCHPLimits() {
  const base = computeCHP(chpState, {});
  const rows = [
    { label:'No heat demand at all', inputs:{...chpState, heatFrac:0}, lim:{} },
    { label:'Low power-to-heat site', inputs:{...chpState, heatFrac:0.30}, lim:{} },
    { label:'Seasonal — summer heat drops to 20%', inputs:{...chpState}, lim:{seasonal:true} },
    { label:'Long heat distribution (500 m)', inputs:{...chpState}, lim:{distance:true} },
    { label:'Modern efficient grid (η_grid = 0.60)', inputs:{...chpState}, lim:{goodgrid:true} },
    { label:'Old steam-turbine CHP (η_e = 0.25)', inputs:{...chpState}, lim:{oldchp:true} }
  ];
  document.getElementById('lim-base-pes').textContent = (base.PES*100).toFixed(1) + '%';
  document.getElementById('lim-base-money').textContent = '$' + base.savings.toLocaleString('en',{maximumFractionDigits:0}) + '/y';
  let html = '';
  rows.forEach(row => {
    const r = computeCHP(row.inputs, row.lim);
    const pesColor = r.PES >= 0.10 ? '#22543d' : (r.PES >= 0 ? '#7b341e' : '#742a2a');
    const monColor = r.savings >= 0 ? '#22543d' : '#742a2a';
    const pesV = r.PES >= 0.10 ? 'BENEFICIAL' : (r.PES >= 0 ? 'MARGINAL' : 'NOT BENEFICIAL');
    const monV = r.savings >= 0 ? 'SAVES MONEY' : 'COSTS MONEY';
    html += '<div class="limit-card ' + (r.PES >= 0.10 ? 'ok' : (r.PES >= 0 ? 'medium' : '')) + '">' +
      '<h3>' + row.label + '</h3>' +
      '<p>PES = <span class="limit-metric" style="color:' + pesColor + '">' + (r.PES*100).toFixed(1) + '%</span> — <strong>' + pesV + '</strong></p>' +
      '<p>Annual savings = <span class="limit-metric" style="color:' + monColor + '">$' + r.savings.toLocaleString('en',{maximumFractionDigits:0}) + '/y</span> — <strong>' + monV + '</strong></p>' +
    '</div>';
  });
  document.getElementById('lim-results').innerHTML = html;
  const pesBads = rows.map(row => computeCHP(row.inputs, row.lim)).filter(r => r.PES < 0);
  const v = document.getElementById('limits-verdict');
  if (pesBads.length === 0) { v.className = 'verdict ok'; v.textContent = 'CHP still saves primary energy under all toggles.'; }
  else { v.className = 'verdict bad'; v.textContent = pesBads.length + ' of 6 limitations drop CHP into negative PES.'; }
}

const CHP_SCENARIOS = [
  {id:'refinery_pinch', name:'DEFAULT — Refinery pinch-led CHP', desc:'European refinery. Backpressure steam turbine. η_e = 0.20, η_th = 0.45. Reported: $3.2M/y.', setup: {fuelIn:1000, etaE:0.20, etaTh:0.45, etaGrid:0.55, etaBoiler:0.90, heatFrac:1.00, hours:8000, priceFuel:0.025, priceElec:0.120}, forcedLim: {}},
  {id:'gas_engine_heat', name:'Gas engine with full heat use', desc:'η_e = 0.42, η_th = 0.45.', setup: {fuelIn:1000, etaE:0.42, etaTh:0.45, etaGrid:0.55, etaBoiler:0.90, heatFrac:1.00, hours:4000, priceFuel:0.030, priceElec:0.150}, forcedLim: {}},
  {id:'gas_engine_noheat', name:'Gas engine — heat dumped', desc:'No heat demand.', setup: {fuelIn:1000, etaE:0.42, etaTh:0.45, etaGrid:0.55, etaBoiler:0.90, heatFrac:0, hours:4000, priceFuel:0.030, priceElec:0.150}, forcedLim: {}},
  {id:'old_steam', name:'Old steam turbine + modern grid', desc:'η_e = 0.25, η_grid = 0.60.', setup: {fuelIn:1000, etaE:0.25, etaTh:0.55, etaGrid:0.60, etaBoiler:0.90, heatFrac:1.00, hours:4000, priceFuel:0.030, priceElec:0.150}, forcedLim: {}},
  {id:'data_centre', name:'Data centre — power-first site', desc:'20% heat demand.', setup: {fuelIn:1000, etaE:0.42, etaTh:0.45, etaGrid:0.55, etaBoiler:0.90, heatFrac:0.20, hours:6000, priceFuel:0.030, priceElec:0.150}, forcedLim: {}},
  {id:'district_heat', name:'District heating — heat-first site', desc:'2× heat demand.', setup: {fuelIn:1000, etaE:0.42, etaTh:0.45, etaGrid:0.55, etaBoiler:0.90, heatFrac:2.00, hours:6000, priceFuel:0.030, priceElec:0.150}, forcedLim: {}},
  {id:'seasonal_heat', name:'Seasonal — summer heat drops', desc:'Half-year full, half-year 20%.', setup: {fuelIn:1000, etaE:0.42, etaTh:0.45, etaGrid:0.55, etaBoiler:0.90, heatFrac:1.00, hours:4000, priceFuel:0.030, priceElec:0.150}, forcedLim: {seasonal:true}}
];

function loadCHPScenario(id) {
  const sc = CHP_SCENARIOS.find(s => s.id === id);
  Object.assign(chpState, sc.setup);
  chpState.lim = {noheat:false, lowratio:false, seasonal:false, distance:false, goodgrid:false, oldchp:false};
  if (sc.forcedLim) Object.assign(chpState.lim, sc.forcedLim);
  document.getElementById('fuelIn').value = chpState.fuelIn;
  document.getElementById('etaE').value = chpState.etaE;
  document.getElementById('etaTh').value = chpState.etaTh;
  document.getElementById('etaGrid').value = chpState.etaGrid;
  document.getElementById('etaBoiler').value = chpState.etaBoiler;
  document.getElementById('heatFrac').value = chpState.heatFrac;
  document.getElementById('hours').value = chpState.hours;
  document.getElementById('priceFuel').value = chpState.priceFuel;
  document.getElementById('priceElec').value = chpState.priceElec;
  document.getElementById('heatFracEco').value = chpState.heatFrac.toFixed(2);
  document.getElementById('lim-noheat').checked = chpState.lim.noheat;
  document.getElementById('lim-lowratio').checked = chpState.lim.lowratio;
  document.getElementById('lim-seasonal').checked = chpState.lim.seasonal;
  document.getElementById('lim-distance').checked = chpState.lim.distance;
  document.getElementById('lim-goodgrid').checked = chpState.lim.goodgrid;
  document.getElementById('lim-oldchp').checked = chpState.lim.oldchp;
  document.getElementById('scenario-desc-chp').textContent = sc.desc;
  recalcCHP();
  renderCHPScenarioComparison();
  document.querySelectorAll('#scenario-buttons-chp .scenario-btn').forEach(b => b.classList.toggle('active', b.dataset.id === id));
}

function renderCHPScenarioComparison() {
  let html = '<div class="output">';
  CHP_SCENARIOS.forEach(sc => {
    const saved = {...chpState};
    Object.assign(chpState, sc.setup);
    if (sc.forcedLim) Object.assign(chpState.lim, sc.forcedLim);
    const r = computeCHP(chpState, sc.forcedLim || {});
    Object.assign(chpState, saved);
    const tag = sc.id === 'refinery_pinch' ? ' <strong>(default)</strong>' : '';
    html += '<div class="line"><span class="label">' + sc.name + tag + '</span><span class="value">PES ' + (r.PES*100).toFixed(1) + '% · $' + r.savings.toLocaleString('en',{maximumFractionDigits:0}) + '/y</span></div>';
  });
  html += '</div>';
  document.getElementById('scenario-out-chp').innerHTML = html;
}

function syncCHPLabels() {
  document.getElementById('fuelIn-disp').textContent = chpState.fuelIn.toLocaleString() + ' kW';
  document.getElementById('etaE-disp').textContent = chpState.etaE.toFixed(2);
  document.getElementById('etaTh-disp').textContent = chpState.etaTh.toFixed(2);
  document.getElementById('etaGrid-disp').textContent = chpState.etaGrid.toFixed(2);
  document.getElementById('etaBoiler-disp').textContent = chpState.etaBoiler.toFixed(2);
  document.getElementById('heatFrac-disp').textContent = chpState.heatFrac.toFixed(2) + '×';
}

function recalcCHP() {
  syncCHPLabels();
  renderCHPEfficiency();
  renderCHPHeat();
  renderCHPEconomics();
  renderCHPLimits();
  updateDashboard();
}

/* BASIS MODULE */
const $ = id => document.getElementById(id);
const num = id => parseFloat($(id).value) || 0;
const fmt = (v, d) => { d = d === undefined ? 2 : d; return v.toLocaleString('en-GB', { minimumFractionDigits: d, maximumFractionDigits: d }); };
function verdict(el, message, level) { el.textContent = message; el.className = 'verdict ' + (level || 'ok'); }

function calcFuel() {
  const V = num('f_flow'), MW = num('f_mw'), lhv = num('f_lhv_val');
  const hv = document.querySelector('input[name="f_hv"]:checked').value;
  const ref = document.querySelector('input[name="f_ref"]:checked').value;
  const mref = document.querySelector('input[name="f_mref"]:checked').value;
  const Tref = parseFloat(ref) + 273.15, Tmref = parseFloat(mref) + 273.15;
  const Vm = 22.414 * Tref / 273.15, Vm_meter = 22.414 * Tmref / 273.15;
  const V_corrected = V * (Vm / Vm_meter);
  const n = V_corrected / Vm;
  const Q_LHV = n * MW * lhv / 3600;
  const Q = (hv === 'LHV') ? Q_LHV : Q_LHV * 1.11;
  $('f_out').innerHTML =
    '<div class="line"><span class="label">Molar flow (kmol/h)</span><span class="value">' + fmt(n) + '</span></div>' +
    '<div class="line"><span class="label">Flow adjusted from ' + mref + ' to ' + ref + ' C</span><span class="value">' + fmt(V_corrected,1) + ' m3/h</span></div>' +
    '<div class="line"><span class="label">Energy at LHV</span><span class="value">' + fmt(Q_LHV) + ' MW</span></div>' +
    '<div class="line"><span class="label">Energy at ' + hv + '</span><span class="value"><strong>' + fmt(Q) + ' MW</strong></span></div>';
  let msg = 'Reported as ' + hv + ' at ' + ref + ' C: ' + fmt(Q) + ' MW.';
  if (hv === 'HHV') msg += ' HHV includes condensation energy - 11% higher.';
  verdict($('f_verdict'), msg, hv === 'HHV' ? 'warn' : 'ok');
  updateDashboard();
}

function calcMeter() {
  const Vdry = num('m_dry'), Vwet = num('m_wet');
  const mwCal = parseFloat(document.querySelector('input[name="m_cal"]:checked').value);
  const mwAct = num('m_actmw');
  const biasOn = document.getElementById('m_bias').checked;
  const tCorrOn = document.getElementById('m_tcorr').checked;
  const waterOn = document.getElementById('m_water').checked;
  const T = num('m_temp'), pH2O = num('m_ph2o'), P = num('m_p');
  const fBias = biasOn ? Math.sqrt(mwAct / mwCal) : 1;
  const VdryCorr = Vdry * fBias;
  const fT = tCorrOn ? 288.15 / (T + 273.15) : 1;
  const fDry = waterOn ? (1 - pH2O / P) : 1;
  const VwetCorr = Vwet * fT * fDry;
  const yH2O = pH2O / P;
  const Vwater = waterOn ? yH2O * VwetCorr : 0;
  const Vexpected = VwetCorr - Vwater;
  const gap = Vexpected - VdryCorr, gapPct = gap / Math.max(Vexpected, 1) * 100;
  $('m_out').innerHTML =
    '<div class="line"><span class="label">Orifice bias factor</span><span class="value">' + fmt(fBias,4) + '</span></div>' +
    '<div class="line"><span class="label">Dry-gas corrected</span><span class="value">' + fmt(VdryCorr,0) + ' m3/h</span></div>' +
    '<div class="line"><span class="label">Wet-feed corrected</span><span class="value">' + fmt(VwetCorr,0) + ' m3/h</span></div>' +
    '<div class="line"><span class="label">Expected dry-gas flow</span><span class="value"><strong>' + fmt(Vexpected,0) + ' m3/h</strong></span></div>' +
    '<div class="line"><span class="label">Gap</span><span class="value">' + fmt(gap,0) + ' (' + fmt(gapPct,1) + '%)</span></div>';
  const absGap = Math.abs(gapPct);
  if (absGap < 2) verdict($('m_verdict'), 'Meters agree within ' + fmt(absGap,1) + '%.', 'ok');
  else if (absGap < 10) verdict($('m_verdict'), 'Meters differ by ' + fmt(absGap,1) + '%.', 'warn');
  else verdict($('m_verdict'), 'Meters differ by ' + fmt(absGap,1) + '% - the mystery gas trap.', 'bad');
}

function calcCombustion() {
  const fuel = num('c_fuel');
  const yCH4 = num('c_ch4')/100, yC2 = num('c_c2')/100, yC3 = num('c_c3')/100;
  const o2 = num('c_o2');
  const basis = document.querySelector('input[name="c_obasis"]:checked').value;
  const o2perFuel = 2*yCH4 + 3.5*yC2 + 5*yC3;
  const o2Stoich = fuel * o2perFuel;
  const airStoich = o2Stoich / 0.21;
  const o2dry = (basis === 'wet') ? o2 / (1 - 0.12) : o2;
  const EA = o2dry / (20.9 - o2dry);
  const airActual = airStoich * (1 + EA);
  $('c_out').innerHTML =
    '<div class="line"><span class="label">Stoich O2 (kmol/h)</span><span class="value">' + fmt(o2Stoich,2) + '</span></div>' +
    '<div class="line"><span class="label">Stoich air (kmol/h)</span><span class="value">' + fmt(airStoich,2) + '</span></div>' +
    '<div class="line"><span class="label">O2 basis</span><span class="value">' + basis + '</span></div>' +
    '<div class="line"><span class="label">O2 dry-basis</span><span class="value">' + fmt(o2dry,2) + ' mol%</span></div>' +
    '<div class="line"><span class="label">Excess air</span><span class="value">' + fmt(EA*100,1) + '%</span></div>' +
    '<div class="line"><span class="label">Actual air</span><span class="value"><strong>' + fmt(airActual,2) + ' kmol/h</strong></span></div>';
  if (EA > 0.25) verdict($('c_verdict'), 'Excess air ' + fmt(EA*100,1) + '% is high.', 'warn');
  else if (EA < 0.05) verdict($('c_verdict'), 'Excess air ' + fmt(EA*100,1) + '% is below 5%.', 'bad');
  else verdict($('c_verdict'), 'Excess air ' + fmt(EA*100,1) + '% OK.', 'ok');
}

function calcCompressor() {
  const T1 = num('k_t1'), T2 = num('k_t2'), P1 = num('k_p1'), P2 = num('k_p2');
  const kD = num('k_design'), kA = num('k_actual');
  const which = document.querySelector('input[name="k_used"]:checked').value;
  const power = num('k_power');
  const r = P2 / P1;
  const etaTrue = ((kA - 1) / kA) * Math.log(r) / Math.log(T2 / T1);
  const etaNaive = ((kD - 1) / kD) * Math.log(r) / Math.log(T2 / T1);
  const etaReported = (which === 'design') ? etaNaive : etaTrue;
  const annualSaving = power * (etaNaive - etaTrue) / Math.max(etaNaive, 0.001) * 8000 / 1000;
  $('k_out').innerHTML =
    '<div class="line"><span class="label">Pressure ratio r</span><span class="value">' + fmt(r,3) + '</span></div>' +
    '<div class="line"><span class="label">eta using design k=' + kD + '</span><span class="value">' + fmt(etaNaive*100,1) + '%</span></div>' +
    '<div class="line"><span class="label">eta using actual k=' + kA + '</span><span class="value">' + fmt(etaTrue*100,1) + '%</span></div>' +
    '<div class="line"><span class="label">Reported (' + which + ')</span><span class="value"><strong>' + fmt(etaReported*100,1) + '%</strong></span></div>' +
    '<div class="line"><span class="label">Annual delta</span><span class="value">' + fmt(annualSaving,0) + ' MWh/y</span></div>';
  if (which === 'design') verdict($('k_verdict'), 'Dashboard uses design k (' + kD + ') - WRONG. True eta = ' + fmt(etaTrue*100,1) + '%.', 'bad');
  else verdict($('k_verdict'), 'Actual k in use. Delta = ' + fmt((etaTrue-etaNaive)*100,1) + ' points.', 'ok');
}

function calcLetdown() {
  const mdot = num('l_flow'), T1 = num('l_t1'), P1 = num('l_p1'), P2 = num('l_p2');
  const mu = parseFloat(document.querySelector('input[name="l_mu"]:checked').value);
  const T_Hyd = num('l_thyd'), R = num('l_r'), T0 = num('l_t0');
  const preheatOn = document.getElementById('l_preheat').checked;
  const margin = num('l_margin');
  const dP = P1 - P2, dT = mu * dP, T2 = T1 - dT;
  const hydrateMargin = T2 - T_Hyd;
  const exergyP = mdot * R * T0 * Math.log(P1 / P2);
  const cp = 2.5;
  let preheatDuty = 0;
  if (preheatOn) {
    const requiredT2 = T_Hyd + margin;
    preheatDuty = mdot * cp * Math.max(0, requiredT2 - T2);
  }
  $('l_out').innerHTML =
    '<div class="line"><span class="label">JT cooling</span><span class="value">' + fmt(dT,1) + ' C</span></div>' +
    '<div class="line"><span class="label">Outlet T</span><span class="value">' + fmt(T2,1) + ' C</span></div>' +
    '<div class="line"><span class="label">Hydrate margin</span><span class="value">' + fmt(hydrateMargin,1) + ' C (need ' + fmt(margin,1) + ')</span></div>' +
    '<div class="line"><span class="label">Pressure exergy</span><span class="value">' + fmt(exergyP/1000,2) + ' MW</span></div>' +
    (preheatOn ? '<div class="line"><span class="label">Preheat duty</span><span class="value">' + fmt(preheatDuty,0) + ' kW</span></div>' : '');
  if (hydrateMargin < 0) verdict($('l_verdict'), 'Hydrate margin NEGATIVE.', 'bad');
  else if (hydrateMargin < margin) verdict($('l_verdict'), 'Margin ' + fmt(hydrateMargin,1) + ' C < required ' + fmt(margin,1) + ' C.', 'warn');
  else verdict($('l_verdict'), 'Margin ' + fmt(hydrateMargin,1) + ' C healthy.', 'ok');
}

function calcSummary() {
  const Qraw = num('s_raw'), fBias = num('s_bias'), fComp = num('s_comp');
  const hv = document.querySelector('input[name="s_hv"]:checked').value;
  const ref = document.querySelector('input[name="s_ref"]:checked').value;
  const applyBias = document.getElementById('s_apply_bias').checked;
  const applyComp = document.getElementById('s_apply_comp').checked;
  const fHV = (hv === 'HHV') ? 1.11 : 1.00;
  const fRef = (ref === '0') ? 1.055 : 1.00;
  let Q = Qraw;
  if (applyBias) Q *= fBias;
  if (applyComp) Q *= fComp;
  Q *= fHV * fRef;
  $('s_out').innerHTML =
    '<div class="line"><span class="label">Raw</span><span class="value">' + fmt(Qraw) + ' MW</span></div>' +
    '<div class="line"><span class="label">Corrected</span><span class="value"><strong>' + fmt(Q) + ' MW</strong></span></div>' +
    '<div class="line"><span class="label">Delta</span><span class="value">' + fmt(Q-Qraw) + ' MW (' + fmt((Q/Qraw-1)*100,1) + '%)</span></div>';
  const delta = (Q/Qraw - 1)*100;
  if (Math.abs(delta) < 2) verdict($('s_verdict'), 'Within 2% of raw.', 'ok');
  else if (Math.abs(delta) < 10) verdict($('s_verdict'), 'Differs by ' + fmt(delta,1) + '%.', 'warn');
  else verdict($('s_verdict'), 'Differs by ' + fmt(delta,1) + '% - basis error scale.', 'bad');
  if (pinchState.syncBasis) recalcPinch();
  updateDashboard();
}

function recalcBasis() {
  calcFuel(); calcMeter(); calcCombustion(); calcCompressor(); calcLetdown(); calcSummary();
}

/* DASHBOARD */
function updateDashboard() {
  const pta = computePTA(pinchState.hot, pinchState.cold, pinchState.dtmin);
  const pinchSavings = pinchState.currentFurnace - pta.qhmin;
  $('dash-pinch-qh').textContent = pta.qhmin.toFixed(2) + ' MW';
  $('dash-pinch-sav').textContent = pinchSavings.toFixed(2) + ' MW';
  $('dash-pinch-dt').textContent = pinchState.dtmin.toFixed(1) + ' °C';
  $('dash-pinch-pinch').textContent = pta.hasPinch ? (pta.pinchT_shifted + pinchState.dtmin/2).toFixed(1) + ' °C' : '—';

  const r = computeCHP(chpState, {});
  $('dash-chp-pes').textContent = (r.PES*100).toFixed(1) + '%';
  $('dash-chp-money').textContent = '$' + r.savings.toLocaleString('en', {maximumFractionDigits:0}) + '/y';
  $('dash-chp-ratio').textContent = r.ratio.toFixed(2);
  $('dash-chp-eta').textContent = (r.etaTotal*100).toFixed(1) + '%';

  const Qraw = num('s_raw'), fBias = num('s_bias'), fComp = num('s_comp');
  const hv = document.querySelector('input[name="s_hv"]:checked').value;
  const ref = document.querySelector('input[name="s_ref"]:checked').value;
  const applyBias = document.getElementById('s_apply_bias').checked;
  const applyComp = document.getElementById('s_apply_comp').checked;
  let Q = Qraw;
  if (applyBias) Q *= fBias;
  if (applyComp) Q *= fComp;
  Q *= (hv === 'HHV' ? 1.11 : 1.00) * (ref === '0' ? 1.055 : 1.00);
  $('dash-basis-Q').textContent = Q.toFixed(2) + ' MW';
  $('dash-basis-raw').textContent = Qraw.toFixed(2) + ' MW';
  $('dash-basis-bias').textContent = fBias.toFixed(3);
  $('dash-basis-comp').textContent = fComp.toFixed(3);

  // J-T summary on dashboard
  const dpJt = jtState.dp;
  const downDewJt = (38.0 - 0.32 * dpJt) + (jtState.heavywell ? 4.0 : 0.0);
  const tDownJt = 45.0 + (jtState.heater ? 15.0 : 0.0) - (jtState.coldnight ? 6.0 : 0.0) - 0.4 * dpJt;
  const marginJt = tDownJt - downDewJt;
  const floodedJt = marginJt < 0;
  const erosionJt = (floodedJt && jtState.months > 0)
    ? Math.min(45.0, jtState.months * 3.2 * Math.min(1.5, 1.0 + Math.abs(marginJt) / 15.0))
    : 0;
  const healthJt = Math.max(55.0, 100.0 - erosionJt);
  const effJt = Math.max(45.0, 84.0 - erosionJt);
  $('dash-jt-margin').textContent = (marginJt >= 0 ? '+' : '') + marginJt.toFixed(1) + ' °C';
  $('dash-jt-mesh').textContent = floodedJt ? 'Flooded' : (marginJt < 2 ? 'At Risk' : 'Normal');
  $('dash-jt-eff').textContent = effJt.toFixed(1) + '%';
  $('dash-jt-health').textContent = healthJt.toFixed(0) + '%';

  $('dash-detail').innerHTML =
    '<div class="line"><span class="label">Pinch — ΔTmin / Q_H,min / Q_C,min</span><span class="value">' + pinchState.dtmin.toFixed(1) + ' °C / ' + pta.qhmin.toFixed(2) + ' / ' + pta.qcmin.toFixed(2) + ' MW</span></div>' +
    '<div class="line"><span class="label">Pinch — current furnace → target savings</span><span class="value">' + pinchState.currentFurnace.toFixed(2) + ' → ' + pta.qhmin.toFixed(2) + ' MW (' + pinchSavings.toFixed(2) + ' MW saved)</span></div>' +
    '<div class="line"><span class="label">CHP — PES / η_total / P : Q</span><span class="value">' + (r.PES*100).toFixed(1) + '% / ' + (r.etaTotal*100).toFixed(1) + '% / ' + r.P.toFixed(0) + ' : ' + r.Q.toFixed(0) + ' kW</span></div>' +
    '<div class="line"><span class="label">CHP — annual savings</span><span class="value">$' + r.savings.toLocaleString('en', {maximumFractionDigits:0}) + '/y</span></div>' +
    '<div class="line"><span class="label">Basis — raw → corrected fuel energy</span><span class="value">' + Qraw.toFixed(2) + ' → ' + Q.toFixed(2) + ' MW (' + ((Q/Qraw-1)*100).toFixed(1) + '%)</span></div>' +
    '<div class="line"><span class="label">J-T — margin / mesh / comp eff / health</span><span class="value">' + (marginJt >= 0 ? '+' : '') + marginJt.toFixed(1) + ' °C / ' + (floodedJt ? 'Flooded' : 'Normal') + ' / ' + effJt.toFixed(1) + '% / ' + healthJt.toFixed(0) + '%</span></div>' +
    '<div class="line"><span class="label">Cross-link — sync from Basis to Pinch</span><span class="value">' + (pinchState.syncBasis ? 'ON' : 'OFF') + '</span></div>';
}

/* WIRING — J-T PANEL */
document.getElementById('jt-dp').addEventListener('input', e => {
  jtState.dp = parseFloat(e.target.value);
  recalcJT();
});
document.getElementById('jt-months').addEventListener('input', e => {
  jtState.months = parseInt(e.target.value, 10);
  recalcJT();
});
document.getElementById('jt-coldnight').addEventListener('change', e => {
  jtState.coldnight = e.target.checked;
  recalcJT();
});
document.getElementById('jt-heavywell').addEventListener('change', e => {
  jtState.heavywell = e.target.checked;
  recalcJT();
});
document.getElementById('jt-heater').addEventListener('change', e => {
  jtState.heater = e.target.checked;
  recalcJT();
});

/* WIRING — PINCH */
document.getElementById('dtmin').addEventListener('input', e => {
  pinchState.dtmin = parseFloat(e.target.value);
  document.getElementById('dtmin-disp').textContent = pinchState.dtmin;
  recalcPinch();
});
document.getElementById('currentFurnace').addEventListener('input', e => {
  pinchState.currentFurnace = parseFloat(e.target.value) || 0;
  recalcPinch();
});
document.getElementById('currentCooling').addEventListener('input', e => {
  pinchState.currentCooling = parseFloat(e.target.value) || 0;
  recalcPinch();
});
document.getElementById('sync-basis').addEventListener('change', e => {
  pinchState.syncBasis = e.target.checked;
  recalcPinch();
});
document.getElementById('violA').addEventListener('input', () => {
  const pta = computePTA(pinchState.hot, pinchState.cold, pinchState.dtmin);
  renderViolations(pta);
});

document.getElementById('scenario-buttons').innerHTML = PINCH_SCENARIOS.map(s =>
  '<button class="scenario-btn' + (s.id==='kuwait'?' active':'') + '" data-id="' + s.id + '">' + s.name + '</button>'
).join('');
document.querySelectorAll('#scenario-buttons .scenario-btn').forEach(b => b.addEventListener('click', () => loadPinchScenario(b.dataset.id)));

/* WIRING — CHP */
['fuelIn','etaE','etaTh','etaGrid','etaBoiler','heatFrac'].forEach(id => {
  document.getElementById(id).addEventListener('input', e => {
    chpState[id] = parseFloat(e.target.value);
    if (id === 'heatFrac') document.getElementById('heatFracEco').value = chpState[id].toFixed(2);
    recalcCHP();
  });
});
['hours','priceFuel','priceElec','heatFracEco'].forEach(id => {
  document.getElementById(id).addEventListener('input', e => {
    chpState[id] = parseFloat(e.target.value) || 0;
    if (id === 'heatFracEco') {
      chpState.heatFrac = chpState[id];
      document.getElementById('heatFrac').value = chpState.heatFrac;
      document.getElementById('heatFrac-disp').textContent = chpState.heatFrac.toFixed(2) + '×';
    }
    recalcCHP();
  });
});
['lim-noheat','lim-lowratio','lim-seasonal','lim-distance','lim-goodgrid','lim-oldchp'].forEach(id => {
  document.getElementById(id).addEventListener('change', e => {
    const key = id.replace('lim-', '');
    chpState.lim[key] = e.target.checked;
    renderCHPLimits();
  });
});

document.getElementById('scenario-buttons-chp').innerHTML = CHP_SCENARIOS.map(s =>
  '<button class="scenario-btn' + (s.id==='refinery_pinch'?' active':'') + '" data-id="' + s.id + '">' + s.name + '</button>'
).join('');
document.querySelectorAll('#scenario-buttons-chp .scenario-btn').forEach(b => b.addEventListener('click', () => loadCHPScenario(b.dataset.id)));

/* WIRING — BASIS */
['f_flow','f_mw','f_lhv_val','f_lhv','f_hhv','f_ref15','f_ref0','f_ref20','f_mref15','f_mref0','f_mref20'].forEach(id => {
  const el = document.getElementById(id); if (el) el.addEventListener('input', calcFuel);
});
['m_dry','m_wet','m_actmw','m_bias','m_tcorr','m_water','m_temp','m_ph2o','m_p','m_cal_n2','m_cal_air','m_cal_ch4'].forEach(id => {
  const el = document.getElementById(id); if (el) el.addEventListener('input', calcMeter);
});
['c_fuel','c_ch4','c_c2','c_c3','c_o2','c_o2dry','c_o2wet'].forEach(id => {
  const el = document.getElementById(id); if (el) el.addEventListener('input', calcCombustion);
});
['k_t1','k_t2','k_p1','k_p2','k_design','k_actual','k_use_design','k_use_actual','k_power'].forEach(id => {
  const el = document.getElementById(id); if (el) el.addEventListener('input', calcCompressor);
});
['l_flow','l_t1','l_p1','l_p2','l_mu_lean','l_mu_rich','l_thyd','l_r','l_t0','l_preheat','l_margin'].forEach(id => {
  const el = document.getElementById(id); if (el) el.addEventListener('input', calcLetdown);
});
['s_raw','s_bias','s_comp','s_lhv','s_hhv','s_ref15','s_ref0','s_apply_bias','s_apply_comp'].forEach(id => {
  const el = document.getElementById(id); if (el) el.addEventListener('input', calcSummary);
});

/* Initial render and default selections */
renderPinchTables();
recalcPinch();
loadPinchScenario('kuwait');
syncCHPLabels();
recalcCHP();
loadCHPScenario('refinery_pinch');
recalcBasis();
recalcJT();
gotoSection('dashboard');
</script>
</body>
</html>
"""

components.html(HTML, height=2500, scrolling=True)
