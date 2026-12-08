#!/usr/bin/env python3
"""Generate dark and light animated terminal SVGs for the PeterYouseph GitHub profile."""

from pathlib import Path
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "titlebar": "#161b22",
        "stage_bg": "#141a24",
        "border": "#30363d",
        "divider": "#21262d",
        "text": "#e6edf3",
        "muted": "#8b949e",
        "subtle": "#6e7681",
        "accent": "#58a6ff",
        "green": "#3fb950",
        "purple": "#bc8cff",
        "amber": "#d29922",
        "red": "#f85149",
        "cyan": "#39c5cf",
        "cat_fur": "#1b2029",
        "cat_outline": "#485263",
        "cat_highlight": "#2d3545",
        "cat_ear_inner": "#e87aa4",
        "cat_mouth": "#9aa5b1",
        "cat_whisker": "#6e7681",
        "cat_eye_iris": "#f2cc60",
        "cat_pupil": "#0d1117",
        "glasses_frame": "#d0d7de",
        "glasses_tint": "#79c0ff",
        "glasses_tint_opacity": "0.14",
        "headphone": "#c9d1d9",
        "headphone_pad": "#6e7681",
        "headphone_stroke": "#8b949e",
        "monitor_bezel": "#21262d",
        "monitor_stroke": "#3b434f",
        "screen_bg": "#090d13",
        "desk": "#3b434f",
        "wave_base": "#21262d",
        "wave_pulse": "#3fb950",
        "pill_bg": "#13231a",
        "pill_border": "#238636",
        "swatches": [
            "#21262d",
            "#f85149",
            "#3fb950",
            "#d29922",
            "#58a6ff",
            "#bc8cff",
            "#39c5cf",
            "#e6edf3",
        ],
    },
    "light": {
        "bg": "#ffffff",
        "titlebar": "#f6f8fa",
        "stage_bg": "#f6f8fa",
        "border": "#d0d7de",
        "divider": "#eaeef2",
        "text": "#1f2328",
        "muted": "#57606a",
        "subtle": "#6e7781",
        "accent": "#0969da",
        "green": "#1a7f37",
        "purple": "#8250df",
        "amber": "#9a6700",
        "red": "#cf222e",
        "cyan": "#0a7e8c",
        "cat_fur": "#181c23",
        "cat_outline": "#0d1117",
        "cat_highlight": "#2d333f",
        "cat_ear_inner": "#e06c9f",
        "cat_mouth": "#c9d1d9",
        "cat_whisker": "#57606a",
        "cat_eye_iris": "#eab308",
        "cat_pupil": "#0d1117",
        "glasses_frame": "#8c959f",
        "glasses_tint": "#ffffff",
        "glasses_tint_opacity": "0.24",
        "headphone": "#bcc5ce",
        "headphone_pad": "#57606a",
        "headphone_stroke": "#8c959f",
        "monitor_bezel": "#e6ebf1",
        "monitor_stroke": "#afb8c1",
        "screen_bg": "#1f2328",
        "desk": "#afb8c1",
        "wave_base": "#d8dee4",
        "wave_pulse": "#1a7f37",
        "pill_bg": "#dafbe1",
        "pill_border": "#4ac26b",
        "swatches": [
            "#24292f",
            "#cf222e",
            "#1a7f37",
            "#9a6700",
            "#0969da",
            "#8250df",
            "#0a7e8c",
            "#6e7781",
        ],
    },
}

PROFILE_ROWS = [
    ("Name", "José Pedro Cândido Lopes Peres"),
    ("Role", "Software Engineer & M.Sc. Researcher"),
    ("Work", "LEDES (SIGFAP) · UFMS/UnB Biomed Eng."),
    ("Grad", "M.Sc. CS (UFMS) · MBA Data (USP/ESALQ)"),
    ("B.Sc.", "Computer Engineering · UFMS (2025)"),
    ("Location", "Campo Grande, MS · Brazil"),
    ("Certs", "AWS Cloud Practitioner · AI-Assisted Pro"),
    ("Focus", "Full-Stack · AI/ML · Data · Biomed Signals"),
    ("Languages", "Portuguese · English (Adv) · Spanish (Int)"),
]


def render_tech_cat(t: dict) -> str:
    """Render an animated black tech cat wearing a headset and prescription glasses at a computer."""
    return f'''    <!-- Mini Terminal Stage for Black Tech Cat -->
    <rect x="44" y="100" width="234" height="148" rx="9" fill="{t["stage_bg"]}" stroke="{t["border"]}" stroke-width="1" />
    <line x1="44" y1="120" x2="278" y2="120" stroke="{t["divider"]}" stroke-width="1" />
    <text x="54" y="113.5" class="mono micro" fill="{t["muted"]}">~/tech_cat.sh</text>
    <text x="268" y="113.5" text-anchor="end" class="mono micro" fill="{t["accent"]}">&lt;/&gt;</text>

    <!-- Soft ambient monitor glow toward cat -->
    <polygon points="196,150 142,156 142,188 196,192" fill="url(#screenGlow)" />

    <!-- Desk Surface -->
    <line x1="56" y1="234" x2="266" y2="234" stroke="{t["desk"]}" stroke-width="2" stroke-linecap="round" />

    <!-- Black Cat Tail (gentle sway) -->
    <g class="cat-tail">
      <path d="M 88 228 C 68 226, 62 206, 72 192 C 77 185, 84 188, 82 195" fill="none" stroke="{t["cat_outline"]}" stroke-width="8" stroke-linecap="round" />
      <path d="M 88 228 C 68 226, 62 206, 72 192 C 77 185, 84 188, 82 195" fill="none" stroke="{t["cat_fur"]}" stroke-width="5.8" stroke-linecap="round" />
    </g>

    <!-- Black Cat Body -->
    <path d="M 86 233 L 86 204 C 86 190, 98 184, 114 184 C 129 184, 138 193, 141 210 L 143 233 Z" fill="{t["cat_fur"]}" stroke="{t["cat_outline"]}" stroke-width="1.2" stroke-linejoin="round" />
    <!-- Subtle chest sheen -->
    <ellipse cx="122" cy="212" rx="9" ry="13" fill="{t["cat_highlight"]}" opacity="0.55" />

    <!-- Black Cat Ears -->
    <polygon points="94,154 91,131 112,145" fill="{t["cat_fur"]}" stroke="{t["cat_outline"]}" stroke-width="1.2" stroke-linejoin="round" />
    <polygon points="96,150 95,137 107,146" fill="{t["cat_ear_inner"]}" opacity="0.82" />
    <polygon points="122,145 140,131 141,154" fill="{t["cat_fur"]}" stroke="{t["cat_outline"]}" stroke-width="1.2" stroke-linejoin="round" />
    <polygon points="126,146 137,137 137,150" fill="{t["cat_ear_inner"]}" opacity="0.82" />

    <!-- Headset Band -->
    <path d="M 91 163 C 89 125, 145 125, 143 163" fill="none" stroke="{t["headphone"]}" stroke-width="3.4" stroke-linecap="round" />

    <!-- Black Cat Head -->
    <rect x="92" y="144" width="50" height="42" rx="18" fill="{t["cat_fur"]}" stroke="{t["cat_outline"]}" stroke-width="1.2" />

    <!-- Expressive Golden Cat Eyes (behind prescription lenses) -->
    <g class="cat-eyes">
      <circle cx="115.2" cy="162.5" r="3.1" fill="{t["cat_eye_iris"]}" />
      <ellipse cx="115.9" cy="162.5" rx="1.1" ry="2.2" fill="{t["cat_pupil"]}" />
      <circle cx="114.2" cy="161.3" r="0.85" fill="#ffffff" />

      <circle cx="135.2" cy="162.5" r="3.1" fill="{t["cat_eye_iris"]}" />
      <ellipse cx="135.9" cy="162.5" rx="1.1" ry="2.2" fill="{t["cat_pupil"]}" />
      <circle cx="134.2" cy="161.3" r="0.85" fill="#ffffff" />
    </g>

    <!-- Prescription Glasses (thin frames + translucent clear lenses) -->
    <line x1="97" y1="161.5" x2="106" y2="161.5" stroke="{t["glasses_frame"]}" stroke-width="1.4" />
    <rect x="106" y="156" width="16" height="13" rx="5.5" fill="{t["glasses_tint"]}" fill-opacity="{t["glasses_tint_opacity"]}" stroke="{t["glasses_frame"]}" stroke-width="1.5" />
    <path d="M 122 162 Q 124 159.5 126 162" fill="none" stroke="{t["glasses_frame"]}" stroke-width="1.4" stroke-linecap="round" />
    <rect x="126" y="156" width="16" height="13" rx="5.5" fill="{t["glasses_tint"]}" fill-opacity="{t["glasses_tint_opacity"]}" stroke="{t["glasses_frame"]}" stroke-width="1.5" />
    <!-- Subtle diagonal glass reflection -->
    <line x1="109" y1="166" x2="112.5" y2="159.5" stroke="#ffffff" stroke-width="1.1" stroke-linecap="round" opacity="0.4" />
    <line x1="129" y1="166" x2="132.5" y2="159.5" stroke="#ffffff" stroke-width="1.1" stroke-linecap="round" opacity="0.4" />

    <!-- Cute Nose, Mouth & Whiskers -->
    <polygon points="124,172 127.5,172 125.75,174.4" fill="{t["cat_ear_inner"]}" />
    <path d="M 122 176.4 Q 124 178.4 125.75 176 Q 127.5 178.4 129.5 176.4" fill="none" stroke="{t["cat_mouth"]}" stroke-width="1.2" stroke-linecap="round" />
    <line x1="141" y1="170" x2="150" y2="169" stroke="{t["cat_whisker"]}" stroke-width="1.1" stroke-linecap="round" />
    <line x1="141" y1="174" x2="150" y2="175" stroke="{t["cat_whisker"]}" stroke-width="1.1" stroke-linecap="round" />

    <!-- Headset Earcup + Boom Microphone -->
    <rect x="86" y="154" width="11" height="19" rx="4.5" fill="{t["headphone"]}" stroke="{t["headphone_stroke"]}" stroke-width="0.8" />
    <rect x="94" y="156" width="3" height="15" rx="1.5" fill="{t["headphone_pad"]}" />
    <circle cx="90.5" cy="163.5" r="1.7" fill="{t["accent"]}" />
    <path d="M 91 172 Q 100 184, 117 179.5" fill="none" stroke="{t["headphone"]}" stroke-width="1.7" stroke-linecap="round" />
    <ellipse cx="118.5" cy="179.2" rx="3" ry="2" fill="{t["headphone"]}" stroke="{t["headphone_stroke"]}" stroke-width="0.6" />
    <circle cx="119.6" cy="179.2" r="0.9" fill="{t["green"]}" />

    <!-- Animated Typing Paws -->
    <rect x="135" y="218" width="15" height="7" rx="3.5" fill="{t["cat_fur"]}" stroke="{t["cat_outline"]}" stroke-width="1" class="paw-a" />
    <rect x="148" y="220" width="15" height="7" rx="3.5" fill="{t["cat_fur"]}" stroke="{t["cat_outline"]}" stroke-width="1" class="paw-b" />

    <!-- Mechanical Keyboard -->
    <rect x="142" y="227" width="46" height="6" rx="2" fill="{t["monitor_bezel"]}" stroke="{t["monitor_stroke"]}" stroke-width="1" />
    <line x1="146" y1="227" x2="184" y2="227" stroke="{t["accent"]}" stroke-width="1.4" stroke-dasharray="3 2.5" />

    <!-- Desktop Monitor & Stand -->
    <rect x="223" y="201" width="10" height="26" rx="1.5" fill="{t["monitor_stroke"]}" />
    <rect x="210" y="227" width="36" height="6" rx="2" fill="{t["monitor_bezel"]}" stroke="{t["monitor_stroke"]}" stroke-width="1" />
    <rect x="194" y="143" width="68" height="58" rx="6" fill="{t["monitor_bezel"]}" stroke="{t["monitor_stroke"]}" stroke-width="1.2" />
    <rect x="199" y="148" width="58" height="45" rx="3" fill="{t["screen_bg"]}" />
    <!-- Monitor Power LED -->
    <circle cx="255" cy="197" r="1.4" fill="{t["green"]}" class="status-dot" />

    <!-- Mini Code Lines on Monitor Screen -->
    <rect x="204" y="154" width="16" height="2.6" rx="1.3" fill="{t["purple"]}" />
    <rect x="223" y="154" width="22" height="2.6" rx="1.3" fill="{t["accent"]}" />
    <rect x="208" y="161" width="26" height="2.6" rx="1.3" fill="{t["cyan"]}" />
    <rect x="237" y="161" width="12" height="2.6" rx="1.3" fill="{t["muted"]}" />
    <rect x="208" y="168" width="18" height="2.6" rx="1.3" fill="{t["green"]}" />
    <rect x="229" y="168" width="18" height="2.6" rx="1.3" fill="{t["amber"]}" />
    <rect x="204" y="175" width="30" height="2.6" rx="1.3" fill="{t["accent"]}" opacity="0.85" />
    <rect x="204" y="183" width="9" height="2.8" rx="1.2" fill="{t["green"]}" />
    <rect x="216" y="182" width="4.5" height="5" rx="0.8" fill="{t["green"]}" class="cursor" />'''


def render_terminal_svg(theme_name: str) -> str:
    t = THEMES[theme_name]
    left_center_x = 161

    # Build neofetch key-value lines
    info_lines = []
    info_start_y = 148
    for idx, (label, value) in enumerate(PROFILE_ROWS):
        y = info_start_y + idx * 20.5
        info_lines.append(
            f'    <text x="318" y="{y:.1f}" class="mono key" fill="{t["accent"]}">{escape(label)}</text>\n'
            f'    <text x="402" y="{y:.1f}" class="mono muted" fill="{t["muted"]}">:</text>\n'
            f'    <text x="416" y="{y:.1f}" class="mono val" fill="{t["text"]}">{escape(value)}</text>'
        )
    info_svg = "\n".join(info_lines)

    # Build palette swatches
    swatch_rects = []
    for idx, color in enumerate(t["swatches"]):
        x = 318 + idx * 30
        swatch_rects.append(
            f'    <rect x="{x}" y="334" width="24" height="12" rx="3" fill="{color}" />'
        )
    swatches_svg = "\n".join(swatch_rects)

    # Biomedical ECG/EMG-inspired signal waveform path (centered at x=161, baseline y=306)
    wave_path = (
        "M 48 306 L 82 306 L 90 302 L 98 306 L 112 306 "
        "L 118 313 L 126 282 L 134 321 L 142 300 L 149 306 "
        "L 170 306 L 178 298 L 187 306 L 210 306 "
        "L 216 311 L 222 292 L 228 316 L 234 303 L 240 306 L 274 306"
    )

    tech_cat_svg = render_tech_cat(t)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 412" width="900" height="412" role="img" aria-label="PeterYouseph terminal profile card with black tech cat">
  <title>José Pedro Cândido Lopes Peres (PeterYouseph) — Terminal Profile</title>
  <defs>
    <linearGradient id="screenGlow" x1="1" y1="0.5" x2="0" y2="0.5">
      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.22" />
      <stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0" />
    </linearGradient>
  </defs>
  <style>
    .mono {{
      font-family: 'JetBrains Mono', 'Fira Code', 'Cascadia Code', 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace;
    }}
    .title {{ font-size: 12px; font-weight: 500; }}
    .pill-text {{ font-size: 10.5px; font-weight: 600; letter-spacing: 0.4px; }}
    .cmd {{ font-size: 13px; }}
    .header {{ font-size: 14px; font-weight: 700; }}
    .key {{ font-size: 13px; font-weight: 700; }}
    .val {{ font-size: 13px; font-weight: 400; }}
    .muted {{ font-size: 13px; font-weight: 400; }}
    .micro {{ font-size: 10.5px; font-weight: 500; letter-spacing: 0.3px; }}

    @keyframes blink {{
      0%, 49% {{ opacity: 1; }}
      50%, 100% {{ opacity: 0; }}
    }}
    @keyframes pulseDot {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
    @keyframes sweepWave {{
      0% {{ stroke-dashoffset: 330; }}
      100% {{ stroke-dashoffset: -330; }}
    }}
    @keyframes catBlink {{
      0%, 92%, 100% {{ transform: scaleY(1); }}
      96% {{ transform: scaleY(0.12); }}
    }}
    @keyframes pawTapA {{
      0%, 100% {{ transform: translateY(0px); }}
      50% {{ transform: translateY(-2.2px); }}
    }}
    @keyframes pawTapB {{
      0%, 100% {{ transform: translateY(-2px); }}
      50% {{ transform: translateY(0.4px); }}
    }}
    @keyframes tailSway {{
      0%, 100% {{ transform: rotate(0deg); }}
      50% {{ transform: rotate(-4deg); }}
    }}

    .cursor {{
      animation: blink 1.1s step-end infinite;
    }}
    .status-dot {{
      animation: pulseDot 2.4s ease-in-out infinite;
    }}
    .wave-active {{
      stroke-dasharray: 96 234;
      stroke-dashoffset: 330;
      animation: sweepWave 3.8s linear infinite;
    }}
    .cat-eyes {{
      transform-origin: 125px 162.5px;
      animation: catBlink 4.6s ease-in-out infinite;
    }}
    .paw-a {{
      animation: pawTapA 0.75s ease-in-out infinite;
    }}
    .paw-b {{
      animation: pawTapB 0.75s ease-in-out infinite;
    }}
    .cat-tail {{
      transform-origin: 88px 228px;
      animation: tailSway 3.4s ease-in-out infinite;
    }}

    @media (prefers-reduced-motion: reduce) {{
      .cursor, .status-dot, .wave-active, .cat-eyes, .paw-a, .paw-b, .cat-tail {{
        animation: none;
      }}
      .wave-active {{
        stroke-dasharray: none;
        stroke-dashoffset: 0;
      }}
    }}
  </style>

  <!-- Terminal Window Frame -->
  <rect x="4" y="4" width="892" height="404" rx="12" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1.2" />

  <!-- Title Bar -->
  <path d="M 16 4 H 884 Q 896 4 896 16 V 40 H 4 V 16 Q 4 4 16 4 Z" fill="{t["titlebar"]}" />
  <line x1="4" y1="40" x2="896" y2="40" stroke="{t["border"]}" stroke-width="1" />

  <!-- Window Controls -->
  <circle cx="26" cy="22" r="5.5" fill="#ff5f56" />
  <circle cx="45" cy="22" r="5.5" fill="#ffbd2e" />
  <circle cx="64" cy="22" r="5.5" fill="#27c93f" />

  <!-- Window Title -->
  <text x="450" y="26" text-anchor="middle" class="mono title" fill="{t["muted"]}">peteryouseph@ufms: ~/portfolio — zsh</text>

  <!-- Live Status Pill -->
  <rect x="786" y="11" width="94" height="22" rx="11" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="0.9" />
  <circle cx="801" cy="22" r="3.5" fill="{t["green"]}" class="status-dot" />
  <text x="811" y="25.5" class="mono pill-text" fill="{t["green"]}">ONLINE</text>

  <!-- Command Prompt Header -->
  <text x="28" y="68" class="mono cmd">
    <tspan fill="{t["green"]}" font-weight="700">❯ </tspan><tspan fill="{t["text"]}" font-weight="600">neofetch</tspan><tspan fill="{t["accent"]}"> --profile</tspan><tspan fill="{t["muted"]}"> --user peteryouseph</tspan>
  </text>
  <text x="872" y="68" text-anchor="end" class="mono micro" fill="{t["subtle"]}">[exit 0 · 14ms]</text>
  <line x1="28" y1="82" x2="872" y2="82" stroke="{t["divider"]}" stroke-width="1" />

  <!-- Left Column: Animated Black Tech Cat + Biomedical Signal Trace -->
  <g>
{tech_cat_svg}
    <text x="{left_center_x}" y="267" text-anchor="middle" class="mono micro" fill="{t["muted"]}">BIOMEDICAL · AI · SYSTEMS</text>

    <!-- Static baseline signal -->
    <path d="{wave_path}" fill="none" stroke="{t["wave_base"]}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" />
    <!-- Animated sweep pulse -->
    <path d="{wave_path}" fill="none" stroke="{t["wave_pulse"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="wave-active" />

    <text x="{left_center_x}" y="344" text-anchor="middle" class="mono micro" fill="{t["subtle"]}">UFMS × UnB · EMG / Deep Learning</text>
  </g>

  <!-- Column Divider -->
  <line x1="294" y1="100" x2="294" y2="348" stroke="{t["divider"]}" stroke-width="1" />

  <!-- Right Column: Neofetch Profile Info -->
  <g>
    <text x="318" y="114" class="mono header">
      <tspan fill="{t["green"]}">peteryouseph</tspan><tspan fill="{t["muted"]}">@</tspan><tspan fill="{t["accent"]}">github</tspan>
    </text>
    <line x1="318" y1="125" x2="872" y2="125" stroke="{t["border"]}" stroke-width="1" stroke-dasharray="4 3" />
{info_svg}
{swatches_svg}
  </g>

  <!-- Bottom Interactive Prompt -->
  <line x1="28" y1="364" x2="872" y2="364" stroke="{t["divider"]}" stroke-width="1" />
  <text x="28" y="389" class="mono cmd">
    <tspan fill="{t["green"]}" font-weight="700">peteryouseph</tspan><tspan fill="{t["muted"]}">@</tspan><tspan fill="{t["accent"]}" font-weight="700">portfolio</tspan><tspan fill="{t["muted"]}">:</tspan><tspan fill="{t["purple"]}" font-weight="700">~</tspan><tspan fill="{t["muted"]}">$ </tspan><tspan fill="{t["subtle"]}">ls -la ./sections </tspan><tspan fill="{t["green"]}" class="cursor">█</tspan>
  </text>
  <text x="872" y="389" text-anchor="end" class="mono micro" fill="{t["subtle"]}">expand commands below to explore ↓</text>
</svg>
'''


def render_footer_svg(theme_name: str) -> str:
    t = THEMES[theme_name]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 42" width="900" height="42" role="img" aria-label="Terminal status bar">
  <title>Terminal Status Bar</title>
  <style>
    .mono {{
      font-family: 'JetBrains Mono', 'Fira Code', 'Cascadia Code', 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace;
      font-size: 11.5px;
    }}
    @keyframes blink {{
      0%, 49% {{ opacity: 1; }}
      50%, 100% {{ opacity: 0; }}
    }}
    @keyframes pulseDot {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
    .cursor {{ animation: blink 1.1s step-end infinite; }}
    .dot {{ animation: pulseDot 2.4s ease-in-out infinite; }}
    @media (prefers-reduced-motion: reduce) {{
      .cursor, .dot {{ animation: none; }}
    }}
  </style>

  <rect x="4" y="4" width="892" height="34" rx="8" fill="{t["titlebar"]}" stroke="{t["border"]}" stroke-width="1" />

  <!-- Mode Badge -->
  <rect x="12" y="10" width="66" height="22" rx="5" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="0.8" />
  <circle cx="24" cy="21" r="3" fill="{t["green"]}" class="dot" />
  <text x="33" y="24.5" class="mono" font-weight="700" fill="{t["green"]}">MAIN</text>

  <!-- Left Info -->
  <text x="92" y="25" class="mono" fill="{t["muted"]}">
    <tspan fill="{t["text"]}" font-weight="600">peteryouseph@ufms</tspan><tspan fill="{t["subtle"]}"> │ </tspan><tspan fill="{t["accent"]}">AI · Data · Full-Stack · Biomed</tspan>
  </text>

  <!-- Right Prompt -->
  <text x="880" y="25" text-anchor="end" class="mono" fill="{t["muted"]}">
    <tspan fill="{t["subtle"]}">EOF · </tspan><tspan fill="{t["text"]}">thanks for visiting </tspan><tspan fill="{t["green"]}" class="cursor">█</tspan>
  </text>
</svg>
'''


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    outputs = []
    for theme in ("dark", "light"):
        for kind, fn in (("terminal", render_terminal_svg), ("footer", render_footer_svg)):
            svg = fn(theme)
            ET.fromstring(svg)
            out_path = ASSETS_DIR / f"{kind}-{theme}.svg"
            out_path.write_text(svg, encoding="utf-8")
            outputs.append(out_path)
    print(f"Generated and XML-validated {len(outputs)} SVG assets in {ASSETS_DIR}")


if __name__ == "__main__":
    main()
