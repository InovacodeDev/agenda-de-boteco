from __future__ import annotations

import base64
import concurrent.futures
import shutil
import subprocess
import tempfile
from pathlib import Path
from PIL import Image

REPO_ROOT = Path(__file__).resolve().parents[2]
OUT_ROOT = REPO_ROOT / "docs" / "store-assets"
CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

FONT_SPACE_BOLD = REPO_ROOT / "node_modules/@expo-google-fonts/space-grotesk/700Bold/SpaceGrotesk_700Bold.ttf"
FONT_SPACE_SEMI = REPO_ROOT / "node_modules/@expo-google-fonts/space-grotesk/600SemiBold/SpaceGrotesk_600SemiBold.ttf"
FONT_INTER_REG = REPO_ROOT / "node_modules/@expo-google-fonts/inter/400Regular/Inter_400Regular.ttf"
FONT_INTER_MED = REPO_ROOT / "node_modules/@expo-google-fonts/inter/500Medium/Inter_500Medium.ttf"
FONT_INTER_SEMI = REPO_ROOT / "node_modules/@expo-google-fonts/inter/600SemiBold/Inter_600SemiBold.ttf"
FONT_INTER_BOLD = REPO_ROOT / "node_modules/@expo-google-fonts/inter/700Bold/Inter_700Bold.ttf"

LOGO_WHITE_PATH = REPO_ROOT / "apps/landing/public/logo.png"
ICON_MOBILE_PATH = REPO_ROOT / "apps/mobile/assets/icon.png"
ICON_CLIENT_PATH = REPO_ROOT / "apps/mobile-client/assets/icon.png"


def img_data_uri(path: Path) -> str:
    raw = path.read_bytes()
    return f"data:image/png;base64,{base64.b64encode(raw).decode('ascii')}"


LOGO_WHITE_URI = img_data_uri(LOGO_WHITE_PATH)
LOGO_ICON_URI = img_data_uri(ICON_MOBILE_PATH)

COMMON_CSS = f"""
@font-face {{ font-family: 'Space Grotesk'; src: url('file://{FONT_SPACE_SEMI}') format('truetype'); font-weight: 600; }}
@font-face {{ font-family: 'Space Grotesk'; src: url('file://{FONT_SPACE_BOLD}') format('truetype'); font-weight: 700; }}
@font-face {{ font-family: 'Inter'; src: url('file://{FONT_INTER_REG}') format('truetype'); font-weight: 400; }}
@font-face {{ font-family: 'Inter'; src: url('file://{FONT_INTER_MED}') format('truetype'); font-weight: 500; }}
@font-face {{ font-family: 'Inter'; src: url('file://{FONT_INTER_SEMI}') format('truetype'); font-weight: 600; }}
@font-face {{ font-family: 'Inter'; src: url('file://{FONT_INTER_BOLD}') format('truetype'); font-weight: 700; }}

* {{ box-sizing: border-box; margin: 0; padding: 0; -webkit-font-smoothing: antialiased; }}
html, body {{ width: 100%; height: 100%; overflow: hidden; background: #0F0F0F; color: #FAFAFA; font-family: 'Inter', -apple-system, sans-serif; }}
.font-h {{ font-family: 'Space Grotesk', sans-serif; }}
"""

ICONS = {
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 1 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/></svg>',
    "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
    "sliders": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 17h16M9 4v6M15 14v6"/></svg>',
    "heart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M12 20.5s-7.5-4.7-9.2-9C1.4 8 3.7 4.5 7.4 4.5c2 0 3.6 1 4.6 2.5 1-1.5 2.6-2.5 4.6-2.5 3.7 0 6 3.5 4.6 7-1.7 4.3-9.2 9-9.2 9z"/></svg>',
    "heart-fill": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 20.5s-7.5-4.7-9.2-9C1.4 8 3.7 4.5 7.4 4.5c2 0 3.6 1 4.6 2.5 1-1.5 2.6-2.5 4.6-2.5 3.7 0 6 3.5 4.6 7-1.7 4.3-9.2 9-9.2 9z"/></svg>',
    "calendar": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M16 3v4M8 3v4M3 10h18"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    "ticket": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M3 9a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v1.5a1.5 1.5 0 0 0 0 3V15a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-1.5a1.5 1.5 0 0 0 0-3V9z"/></svg>',
    "house": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1v-9.5z"/></svg>',
    "bell": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9a6 6 0 1 1 12 0c0 6 2.5 7.5 2.5 7.5H3.5S6 15 6 9zM10 20a2 2 0 0 0 4 0"/></svg>',
    "user": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="8" r="4"/><path d="M4.5 20a7.5 7.5 0 0 1 15 0"/></svg>',
    "grid": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg>',
    "mic": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3M8 21h8"/></svg>',
    "store": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9V5h16v4M3 9h18l-1 4H4L3 9zm2 4v7h14v-7"/></svg>',
    "chart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 20h16M7 16v-5M12 16V7M17 16v-8"/></svg>',
    "star": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="m12 2.5 2.9 5.9 6.5.9-4.7 4.6 1.1 6.5L12 17.3l-5.8 3.1 1.1-6.5-4.7-4.6 6.5-.9L12 2.5z"/></svg>',
    "gear": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="3.5"/><path d="M12 3v2.5M12 18.5V21M4.2 7.5l2.2 1.3M17.6 15.2l2.2 1.3M4.2 16.5l2.2-1.3M17.6 8.8l2.2-1.3"/></svg>',
    "plus": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>',
    "more": '<svg viewBox="0 0 24 24" fill="currentColor"><circle cx="5" cy="12" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="19" cy="12" r="2"/></svg>',
    "eye": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M2 12s3.8-7 10-7 10 7 10 7-3.8 7-10 7-10-7-10-7z"/><circle cx="12" cy="12" r="3"/></svg>',
    "pencil": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M16.5 3.5 20.5 7.5 8 20H4v-4L16.5 3.5z"/></svg>',
    "trash": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/></svg>',
    "whatsapp": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 11.5a8 8 0 0 1-11.8 7L4 20l1.5-4.1A8 8 0 1 1 20 11.5z"/><path d="M9.5 9.5c.3 1.8 2.2 3.7 4 4l1.3-1 1.7.8c.2 1-.6 1.8-1.6 1.8-2.8 0-6.2-3.4-6.2-6.2 0-1 .8-1.8 1.8-1.6l.8 1.7-1.8.5z"/></svg>',
    "instagram": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/></svg>',
    "route": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="m12 3 8 18-8-4-8 4 8-18z"/></svg>',
    "back": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5M12 19l-7-7 7-7"/></svg>',
    "share": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 13.5 6.8 4M15.4 6.5l-6.8 4"/></svg>',
    "xmark": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M18 6 6 18M6 6l12 12"/></svg>',
    "info": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 16v-4M12 8h.01"/></svg>',
    "sparkles": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2l2.2 6.8L21 11l-6.8 2.2L12 20l-2.2-6.8L3 11l6.8-2.2L12 2z"/></svg>',
    "pdf": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M9 15h6M9 19h4"/></svg>',
}


def ico(name: str, size: int = 16, color: str = "currentColor") -> str:
    return f'<span style="display:inline-flex;width:{size}px;height:{size}px;color:{color};flex-shrink:0;">{ICONS[name]}</span>'


def consumer_tab_bar(active: str) -> str:
    items = [
        ("feed", "Feed", "house"),
        ("map", "Mapa", "pin"),
        ("fav", "Favoritos", "heart"),
        ("avisos", "Avisos", "bell"),
        ("perfil", "Perfil", "user"),
    ]
    cols = []
    for key, label, icon_name in items:
        c = "#1DD75E" if key == active else "#A6A6A6"
        badge = '<span style="position:absolute;top:-5px;right:-8px;background:#1DD75E;color:#0F0F0F;font-size:10px;font-weight:700;border-radius:999px;padding:1px 5px;">2</span>' if key == "avisos" else ""
        cols.append(f"""
          <div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;color:{c};">
            <div style="position:relative;display:inline-flex;">{ico(icon_name, 21, c)}{badge}</div>
            <span style="font-size:11px;font-weight:500;">{label}</span>
          </div>
        """)
    return f"""
      <div style="height:64px;background:#141414;border-top:1px solid #292929;display:flex;align-items:center;padding:0 8px 4px;flex-shrink:0;">
        {''.join(cols)}
      </div>
    """


def status_pill(color: str, text: str) -> str:
    return f"""
      <span style="display:inline-flex;align-items:center;gap:6px;background:rgba(15,15,15,0.75);padding:3px 9px;border-radius:999px;font-size:11px;font-weight:600;color:{color};white-space:nowrap;">
        <span style="width:7px;height:7px;border-radius:999px;background:{color};"></span>{text}
      </span>
    """


def gradient_badge(label: str) -> str:
    return f"""
      <span style="display:inline-flex;align-items:center;gap:5px;width:fit-content;background:linear-gradient(135deg,#F9A91F,#FF4DA6);color:#0F0F0F;padding:4px 11px;border-radius:999px;font-size:11px;font-weight:700;">
        {ico('sparkles', 11, '#0F0F0F')} {label}
      </span>
    """


def consumer_event_card(ev: dict, compact_banner: bool = False) -> str:
    styles_html = "".join(
        f'<span style="background:rgba(15,15,15,0.72);color:#FAFAFA;padding:4px 10px;border-radius:999px;font-size:11px;font-weight:500;">{s}</span>'
        for s in ev["styles"]
    )
    badge_html = f'<div style="margin-bottom:4px;">{gradient_badge(ev["badge"])}</div>' if ev["badge"] else ""
    attrs_html = "".join(
        f'<span style="background:#1C1C1C;color:#A6A6A6;padding:3px 8px;border-radius:999px;font-size:10px;white-space:nowrap;">{a}</span>'
        for a in ev["attrs"][:3]
    )
    heart = ico("heart-fill", 17, "#1DD75E") if ev["fav"] else ico("heart", 17, "#FAFAFA")
    banner_h = 165 if compact_banner else 190
    return f"""
      <div style="background:#171717;border-radius:16px;overflow:hidden;flex-shrink:0;">
        <div style="height:{banner_h}px;background:{ev['bg']};position:relative;padding:13px;display:flex;flex-direction:column;justify-content:space-between;">
          <div style="position:absolute;inset:0;background:linear-gradient(to bottom,rgba(15,15,15,0.1) 0%,rgba(15,15,15,0.88) 100%);"></div>
          <div style="position:relative;display:flex;justify-content:space-between;align-items:flex-start;">
            <div style="display:flex;gap:6px;">{styles_html}</div>
            <div style="width:34px;height:34px;border-radius:999px;background:rgba(15,15,15,0.45);display:flex;align-items:center;justify-content:center;">{heart}</div>
          </div>
          <div style="position:relative;">
            {badge_html}
            <div class="font-h" style="font-size:21px;font-weight:700;color:#FAFAFA;line-height:1.15;">{ev['name']}</div>
            <div style="font-size:12px;color:#A6A6A6;margin-top:3px;">{ev['attr']}</div>
          </div>
        </div>
        <div style="background:rgba(28,28,28,0.65);border-bottom:1px solid #292929;padding:6px 14px;display:flex;justify-content:space-between;align-items:center;">
          <div style="display:flex;align-items:center;gap:5px;font-size:11px;color:#A6A6A6;">{ico('pin', 12, '#1DD75E')} {ev['dist']}</div>
          <div style="display:flex;align-items:center;gap:5px;font-size:11px;color:#1DD75E;font-weight:600;">{ico('instagram', 12, '#1DD75E')} {ev['ig']}</div>
        </div>
        <div style="background:#141414;padding:11px 14px;display:flex;justify-content:space-between;font-size:12px;">
          <div style="display:flex;flex-direction:column;gap:6px;">
            <div style="display:flex;align-items:center;gap:7px;color:#FAFAFA;">{ico('calendar', 13, '#1DD75E')} {ev['day']}</div>
            <div style="display:flex;align-items:center;gap:7px;color:#FAFAFA;">{ico('pin', 13, '#1DD75E')} {ev['neigh']}</div>
          </div>
          <div style="display:flex;flex-direction:column;align-items:flex-end;gap:6px;">
            <div style="display:flex;align-items:center;gap:7px;color:#FAFAFA;">{ico('clock', 13, '#1DD75E')} {ev['time']}</div>
            <div style="display:flex;align-items:center;gap:7px;color:#1DD75E;font-weight:600;">{ico('ticket', 13, '#1DD75E')} {ev['price']}</div>
          </div>
        </div>
        <div style="background:#141414;border-top:1px solid #292929;padding:9px 14px;display:flex;align-items:center;justify-content:space-between;gap:8px;">
          <div style="display:flex;gap:5px;overflow:hidden;">{attrs_html}</div>
          {status_pill(*ev['status'])}
        </div>
      </div>
    """


def consumer_feed_body(is_tablet: bool) -> str:
    styles = [
        ("🥁", "Pagode", False),
        ("🎶", "Samba", True),
        ("🤠", "Sertanejo", False),
        ("🎸", "Rock", False),
        ("🎤", "MPB", False),
        ("🎷", "Jazz", False),
    ]
    style_cards = "".join(
        f"""
        <div style="width:74px;background:#171717;border:1px solid {'#1DD75E' if sel else 'transparent'};border-radius:14px;padding:9px 6px;display:flex;flex-direction:column;align-items:center;gap:4px;flex-shrink:0;">
          <span style="font-size:20px;line-height:1;">{em}</span>
          <span style="font-size:11px;font-weight:500;color:{'#1DD75E' if sel else '#FAFAFA'};">{nm}</span>
        </div>
        """
        for em, nm, sel in styles
    )
    quick = [
        ("Hoje", True),
        ("Amanhã", False),
        ("Fim de semana", False),
        ("Free", False),
        ("Perto de mim", False),
    ]
    quick_html = "".join(
        f'<span style="background:{"#1DD75E" if on else "#242424"};color:{"#0F0F0F" if on else "#FAFAFA"};padding:7px 14px;border-radius:999px;font-size:12px;font-weight:500;white-space:nowrap;">{lbl}</span>'
        for lbl, on in quick
    )
    events = [
        {
            "name": "Samba do Cais",
            "attr": "Grupo Fundo de Quintal · Boteco do Zé",
            "dist": "450m de mim",
            "ig": "@botecodoze",
            "day": "Hoje",
            "time": "20h — 02h",
            "price": "R$ 20",
            "neigh": "Trindade",
            "styles": ["🎶Samba", "🎤MPB"],
            "badge": "Promoção",
            "status": ("#1DD75E", "Acontecendo agora"),
            "attrs": ["Pet Friendly", "Ao vivo"],
            "bg": "linear-gradient(135deg,#7C2D5A 0%,#351439 60%,#171717 100%)",
            "fav": True,
        },
        {
            "name": "Rock na Lagoa",
            "attr": "Banda Retrovisor · Garage Pub",
            "dist": "1,1km de mim",
            "ig": "@garagepub",
            "day": "Hoje",
            "time": "21h — 01h",
            "price": "Entrada franca",
            "neigh": "Centro",
            "styles": ["🎸Rock"],
            "badge": None,
            "status": ("#F5D90A", "Começa em 1h"),
            "attrs": ["Passa jogo", "Chope artesanal"],
            "bg": "linear-gradient(135deg,#1B4A5C 0%,#12283A 60%,#171717 100%)",
            "fav": False,
        },
    ]
    cards_html = (
        f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;">{consumer_event_card(events[0], True)}{consumer_event_card(events[1], True)}</div>'
        if is_tablet
        else consumer_event_card(events[0], True)
    )
    return f"""
      <div style="flex:1;display:flex;flex-direction:column;background:#0F0F0F;overflow:hidden;">
        <div style="padding:10px 16px;display:flex;align-items:center;justify-content:space-between;">
          <img src="{LOGO_ICON_URI}" style="width:38px;height:38px;border-radius:10px;" />
          <div style="height:34px;background:#242424;border-radius:999px;padding:0 12px;display:flex;align-items:center;gap:6px;font-size:12px;">
            {ico('pin', 13, '#1DD75E')}
            <span style="font-weight:600;color:#FAFAFA;">Florianópolis</span>
            <span style="color:#A6A6A6;">/SC</span>
          </div>
        </div>
        <div style="padding:4px 16px 0;flex:1;display:flex;flex-direction:column;gap:12px;overflow:hidden;">
          <div>
            <div class="font-h" style="font-size:24px;font-weight:700;line-height:1.12;letter-spacing:-0.02em;">
              O que rola em <span style="color:#1DD75E;">Florianópolis</span> hoje?
            </div>
            <div style="font-size:13px;color:#A6A6A6;margin-top:3px;">Cards quentinhos da agenda da noite.</div>
          </div>
          <div style="display:flex;gap:10px;">
            <div style="flex:1;height:44px;background:#242424;border-radius:14px;padding:0 14px;display:flex;align-items:center;gap:8px;color:#A6A6A6;font-size:13px;">
              {ico('search', 16, '#A6A6A6')} Buscar evento, banda ou bar
            </div>
            <div style="width:44px;height:44px;border-radius:14px;background:#242424;position:relative;display:flex;align-items:center;justify-content:center;">
              {ico('sliders', 17, '#FAFAFA')}
              <span style="position:absolute;top:7px;right:7px;width:10px;height:10px;border-radius:999px;background:#1DD75E;border:2px solid #242424;"></span>
            </div>
          </div>
          <div style="background:#1C1C1C;border-radius:999px;padding:4px;display:flex;">
            <div style="flex:1;height:34px;background:#FAFAFA;color:#0F0F0F;border-radius:999px;display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:600;">Eventos</div>
            <div style="flex:1;height:34px;color:#A6A6A6;display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:500;">Bares</div>
          </div>
          <div style="display:flex;gap:7px;overflow:hidden;">{quick_html}</div>
          <div style="display:flex;flex-direction:column;gap:7px;">
            <div style="font-size:11px;font-weight:600;letter-spacing:0.1em;text-transform:uppercase;color:#A6A6A6;">Estilos em alta</div>
            <div style="display:flex;gap:8px;overflow:hidden;">{style_cards}</div>
          </div>
          <div style="font-size:11px;font-weight:600;letter-spacing:0.1em;text-transform:uppercase;color:#A6A6A6;">8 eventos encontrados</div>
          {cards_html}
        </div>
        {consumer_tab_bar('feed')}
      </div>
    """


def consumer_filters_body(is_tablet: bool) -> str:
    def chip(label: str, selected: bool = False) -> str:
        bg = "#1DD75E" if selected else "#242424"
        fg = "#0F0F0F" if selected else "#FAFAFA"
        return f'<span style="background:{bg};color:{fg};padding:7px 14px;border-radius:999px;font-size:12px;font-weight:500;white-space:nowrap;">{label}</span>'

    def search_chip(label: str, active: bool = False) -> str:
        bg = "#F9A91F" if active else "#242424"
        fg = "#0F0F0F" if active else "#F9A91F"
        return f'<span style="background:{bg};color:{fg};border:1px solid #F9A91F;padding:7px 13px;border-radius:999px;font-size:12px;font-weight:600;display:inline-flex;align-items:center;gap:6px;">{ico("search", 13, fg)} {label}</span>'

    def section(title: str, body: str, trailing: str | None = None) -> str:
        tr = f'<span style="font-size:12px;font-weight:600;color:#1DD75E;">{trailing}</span>' if trailing else ""
        return f"""
          <div style="display:flex;flex-direction:column;gap:9px;">
            <div style="display:flex;justify-content:space-between;align-items:center;">
              <span style="font-size:11px;font-weight:600;letter-spacing:0.1em;text-transform:uppercase;color:#A6A6A6;">{title}</span>
              {tr}
            </div>
            {body}
          </div>
        """

    s_data = section("Data", f'<div style="display:flex;flex-wrap:wrap;gap:7px;">{chip("Qualquer dia")}{chip("Hoje", True)}{chip("Amanhã")}{chip("Fim de semana")}</div>')
    s_sort = section("Ordenar por", f'<div style="display:flex;flex-wrap:wrap;gap:7px;">{chip("Data", True)}{chip("Distância")}{chip("Avaliação")}{chip("Preço")}</div>')
    s_city = section("Cidade", f'<div style="display:flex;flex-wrap:wrap;gap:7px;">{chip("Florianópolis (atual)", True)}{chip("São José")}{chip("Palhoça")}{search_chip("Buscar cidade (1)", True)}</div>')
    s_dist = section(
        "Distância",
        '<div style="height:6px;background:#292929;border-radius:999px;position:relative;"><div style="width:32%;height:100%;background:#1DD75E;border-radius:999px;"></div><div style="position:absolute;top:-5px;left:31%;width:16px;height:16px;border-radius:999px;background:#1DD75E;border:2px solid #0F0F0F;"></div></div>',
        "15 km",
    )
    s_style = section(
        "Estilo musical",
        f'<div style="display:flex;flex-wrap:wrap;gap:7px;">{chip("🥁 Pagode")}{chip("🎶 Samba", True)}{chip("🤠 Sertanejo")}{chip("🎸 Rock")}{chip("🎤 MPB", True)}{chip("🎷 Jazz")}</div>',
    )
    s_diff = section(
        "Diferenciais",
        f'<div style="display:flex;align-items:center;gap:6px;font-size:11px;color:#A6A6A6;">{ico("info", 12, "#A6A6A6")} Mostra apenas bares com todos os selecionados</div>'
        f'<div style="display:flex;flex-wrap:wrap;gap:7px;">{chip("Pet Friendly", True)}{chip("Mesa na calçada")}{chip("Chope artesanal")}{chip("Passa jogo")}{search_chip("Buscar diferencial")}</div>',
    )
    s_open = """
      <div style="display:flex;justify-content:space-between;align-items:center;padding-top:4px;">
        <div>
          <div style="font-size:14px;font-weight:600;">Aberto agora</div>
          <div style="font-size:12px;color:#A6A6A6;">Apenas estabelecimentos abertos</div>
        </div>
        <div style="width:44px;height:24px;border-radius:999px;background:#1DD75E;padding:3px;display:flex;justify-content:flex-end;">
          <span style="width:18px;height:18px;border-radius:999px;background:#0F0F0F;"></span>
        </div>
      </div>
    """

    inner = (
        f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;">'
        f'<div style="display:flex;flex-direction:column;gap:18px;">{s_data}{s_sort}{s_city}{s_dist}</div>'
        f'<div style="display:flex;flex-direction:column;gap:18px;">{s_style}{s_diff}{s_open}</div></div>'
        if is_tablet
        else f'<div style="display:flex;flex-direction:column;gap:12px;">{s_data}{s_sort}{s_city}{s_dist}{s_style}{s_diff}</div>'
    )

    return f"""
      <div style="flex:1;min-height:0;display:flex;flex-direction:column;background:rgba(0,0,0,0.85);padding-top:16px;">
        <div style="flex:1;min-height:0;background:#141414;border-top-left-radius:24px;border-top-right-radius:24px;display:flex;flex-direction:column;overflow:hidden;border-top:1px solid #292929;">
          <div style="display:flex;justify-content:center;padding:8px 0 2px;flex-shrink:0;">
            <div style="width:36px;height:4px;border-radius:999px;background:rgba(166,166,166,0.4);"></div>
          </div>
          <div style="padding:4px 18px 10px;border-bottom:1px solid #292929;display:flex;justify-content:space-between;align-items:center;flex-shrink:0;">
            <span class="font-h" style="font-size:21px;font-weight:700;">Filtros</span>
            {ico('xmark', 20, '#A6A6A6')}
          </div>
          <div style="flex:1;min-height:0;padding:12px 18px;overflow:hidden;">
            {inner}
          </div>
          <div style="padding:12px 18px 16px;border-top:1px solid #292929;background:#141414;display:flex;gap:12px;flex-shrink:0;">
            <div style="flex:1;height:44px;border-radius:12px;background:#0F0F0F;border:1px solid rgba(250,250,250,0.45);color:#FAFAFA;display:flex;align-items:center;justify-content:center;font-size:14px;font-weight:600;">Limpar</div>
            <div style="flex:1;height:44px;border-radius:12px;background:#1DD75E;color:#0F0F0F;display:flex;align-items:center;justify-content:center;font-size:14px;font-weight:700;">Aplicar filtros</div>
          </div>
        </div>
      </div>
    """


def consumer_map_body(is_tablet: bool) -> str:
    pins = [
        (25, 27, False),
        (42, 54, True),
        (58, 30, False),
        (34, 74, False),
        (64, 69, False),
    ]
    pins_html = ""
    for top, left, active in pins:
        col = "#3DF57D" if active else "#1DD75E"
        ring = "box-shadow:0 0 0 8px rgba(61,245,125,0.28);" if active else ""
        pins_html += f"""
          <div style="position:absolute;top:{top}%;left:{left}%;transform:translate(-50%,-100%);display:flex;flex-direction:column;align-items:center;">
            {'<div style="background:#171717;border:1px solid #292929;color:#FAFAFA;font-size:11px;font-weight:600;padding:4px 10px;border-radius:10px;margin-bottom:5px;white-space:nowrap;">Boteco do Zé</div>' if active else ''}
            <div style="width:{22 if active else 16}px;height:{22 if active else 16}px;border-radius:999px;background:{col};border:3px solid #0F0F0F;{ring}"></div>
          </div>
        """

    def est_card(initials: str, bg: str, meta: str, name: str, rating: str, neigh: str, attrs: list[str], st_col: str, st_lbl: str, width: str) -> str:
        chips = "".join(f'<span style="background:#1C1C1C;color:#A6A6A6;padding:2px 7px;border-radius:999px;font-size:10px;white-space:nowrap;">{a}</span>' for a in attrs)
        return f"""
          <div style="width:{width};flex-shrink:0;background:#171717;border:1px solid #292929;border-radius:16px;padding:12px;display:flex;gap:12px;box-shadow:0 16px 36px rgba(0,0,0,0.65);">
            <div style="width:76px;height:76px;border-radius:12px;background:{bg};display:flex;align-items:center;justify-content:center;flex-shrink:0;" class="font-h">
              <span style="font-size:22px;font-weight:700;">{initials}</span>
            </div>
            <div style="flex:1;min-width:0;display:flex;flex-direction:column;justify-content:center;gap:4px;">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
                <span style="font-size:11px;color:#A6A6A6;">{meta}</span>
                {status_pill(st_col, st_lbl)}
              </div>
              <div style="display:flex;align-items:center;gap:6px;">
                <span style="font-size:15px;font-weight:600;color:#FAFAFA;">{name}</span>
                {ico('instagram', 13, '#1DD75E')}
              </div>
              <div style="display:flex;align-items:center;gap:8px;font-size:12px;">
                <span style="color:#F9A91F;font-weight:600;display:inline-flex;align-items:center;gap:3px;">{ico('star', 12, '#F9A91F')} {rating}</span>
                <span style="color:#A6A6A6;">{neigh}</span>
              </div>
              <div style="display:flex;gap:5px;overflow:hidden;margin-top:2px;">{chips}</div>
            </div>
          </div>
        """

    card_w = "390px" if is_tablet else "332px"
    return f"""
      <div style="flex:1;display:flex;flex-direction:column;background:#0F0F0F;">
        <div style="padding:10px 16px;display:flex;align-items:center;gap:12px;background:#0F0F0F;border-bottom:1px solid #292929;">
          <img src="{LOGO_ICON_URI}" style="width:38px;height:38px;border-radius:10px;" />
          <span class="font-h" style="font-size:22px;font-weight:700;">Mapa</span>
        </div>
        <div style="position:relative;flex:1;background:#13161C;overflow:hidden;">
          <svg viewBox="0 0 600 800" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%;">
            <rect width="600" height="800" fill="#13161C"/>
            <path d="M-20 620 Q220 560 620 640 L620 820 L-20 820 Z" fill="#0D2533"/>
            <g stroke="#242A36" stroke-width="10" stroke-linecap="round" fill="none">
              <path d="M-20 180 L620 130"/>
              <path d="M-20 380 L620 440"/>
              <path d="M120 -20 L180 650"/>
              <path d="M410 -20 L360 660"/>
            </g>
            <g stroke="#1C212B" stroke-width="4" fill="none">
              <path d="M-20 280 L620 260"/>
              <path d="M260 -20 L270 630"/>
              <path d="M520 -20 L490 650"/>
            </g>
          </svg>
          {pins_html}
          <div style="position:absolute;left:16px;right:0;bottom:16px;display:flex;gap:12px;overflow:hidden;">
            {est_card("BZ", "linear-gradient(135deg,#7C2D5A,#2A1330)", "Boteco · $$", "Boteco do Zé", "4,7 (312)", "Trindade", ["Pet Friendly", "Calçada", "Ao vivo"], "#1DD75E", "Aberto agora", card_w)}
            {est_card("GP", "linear-gradient(135deg,#1B4A5C,#12283A)", "Pub · $$$", "Garage Pub", "4,5 (198)", "Centro", ["Chope artesanal", "Rock"], "#1DD75E", "Aberto agora", card_w)}
          </div>
        </div>
        {consumer_tab_bar('map')}
      </div>
    """


def consumer_detail_body(is_tablet: bool) -> str:
    def info_card(label: str, value: str, icon_name: str, highlight: bool = False) -> str:
        bg = "rgba(29,215,94,0.10)" if highlight else "#1C1C1C"
        bd = "1px solid rgba(29,215,94,0.40)" if highlight else "1px solid transparent"
        vc = "#1DD75E" if highlight else "#FAFAFA"
        return f"""
          <div style="background:{bg};border:{bd};border-radius:16px;padding:14px;">
            <div style="display:flex;align-items:center;gap:6px;font-size:12px;color:#A6A6A6;">{ico(icon_name, 13, '#A6A6A6')} {label}</div>
            <div style="font-size:14px;font-weight:600;color:{vc};margin-top:5px;">{value}</div>
          </div>
        """

    return f"""
      <div style="flex:1;min-height:0;display:flex;flex-direction:column;background:#0F0F0F;overflow:hidden;">
        <div style="height:{210 if is_tablet else 178}px;background:linear-gradient(135deg,#7C2D5A 0%,#351439 60%,#0F0F0F 100%);position:relative;padding:14px 16px;display:flex;flex-direction:column;justify-content:space-between;flex-shrink:0;">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <div style="width:36px;height:36px;border-radius:999px;background:rgba(15,15,15,0.6);display:flex;align-items:center;justify-content:center;">{ico('back', 18, '#FAFAFA')}</div>
            <div style="display:flex;gap:8px;">
              <div style="width:36px;height:36px;border-radius:999px;background:rgba(15,15,15,0.6);display:flex;align-items:center;justify-content:center;">{ico('share', 17, '#FAFAFA')}</div>
              <div style="width:36px;height:36px;border-radius:999px;background:rgba(15,15,15,0.6);display:flex;align-items:center;justify-content:center;">{ico('heart-fill', 17, '#1DD75E')}</div>
            </div>
          </div>
          <div style="display:flex;gap:6px;">
            <span style="background:rgba(15,15,15,0.72);color:#FAFAFA;padding:4px 10px;border-radius:999px;font-size:11px;font-weight:500;">🎶Samba</span>
            <span style="background:rgba(15,15,15,0.72);color:#FAFAFA;padding:4px 10px;border-radius:999px;font-size:11px;font-weight:500;">🎤MPB</span>
          </div>
        </div>

        <div style="padding:16px;flex:1;display:flex;flex-direction:column;gap:14px;overflow:hidden;">
          <div>
            <div class="font-h" style="font-size:24px;font-weight:700;line-height:1.12;">Samba do Cais</div>
            <div style="font-size:14px;color:#A6A6A6;margin-top:3px;">Grupo Fundo de Quintal</div>
            <div style="display:inline-flex;align-items:center;gap:6px;margin-top:5px;color:#1DD75E;font-size:13px;font-weight:500;">{ico('instagram', 14, '#1DD75E')} @botecodoze</div>
          </div>

          <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">
            {info_card("Data", "Hoje", "calendar")}
            {info_card("Horário", "20h — 02h", "clock")}
            {info_card("Local", "Boteco do Zé · Trindade", "pin")}
            {info_card("Entrada", "R$ 20", "ticket", True)}
          </div>

          <div style="background:#171717;border-radius:16px;padding:14px;display:flex;flex-direction:column;gap:6px;">
            {gradient_badge("Promoção")}
            <div style="font-size:13px;color:#FAFAFA;">Chope artesanal em dobro até as 21h para quem chegar cedo.</div>
          </div>

          <div style="display:flex;flex-direction:column;gap:6px;">
            <div style="font-size:11px;font-weight:600;letter-spacing:0.1em;text-transform:uppercase;color:#A6A6A6;">Sobre o evento</div>
            <p style="font-size:13px;color:#FAFAFA;line-height:1.45;">
              Roda de samba tradicional com chope gelado, bolinho de bacalhau e mesa na calçada na Trindade.
            </p>
          </div>
        </div>

        <div style="padding:10px 16px 16px;background:rgba(15,15,15,0.95);display:flex;gap:10px;border-top:1px solid #242424;">
          <div style="flex:1;height:44px;border-radius:12px;background:#0F0F0F;border:1px solid rgba(250,250,250,0.45);color:#FAFAFA;display:flex;align-items:center;justify-content:center;gap:7px;font-size:13px;font-weight:600;">
            {ico('route', 15, '#FAFAFA')} Como chegar
          </div>
          <div style="flex:1;height:44px;border-radius:12px;background:#1DD75E;color:#0F0F0F;display:flex;align-items:center;justify-content:center;gap:7px;font-size:13px;font-weight:700;">
            {ico('store', 15, '#0F0F0F')} Ver estabelecimento
          </div>
        </div>
      </div>
    """


def panel_shell(active: str, body_html: str, is_tablet: bool) -> str:
    topbar = """
      <div style="height:56px;padding:0 18px;background:#0F0F0F;border-bottom:1px solid #292929;display:flex;align-items:center;justify-content:space-between;flex-shrink:0;">
        <div style="display:flex;align-items:center;gap:10px;">
          <div style="width:32px;height:32px;border-radius:8px;background:linear-gradient(135deg,#7C2D5A,#2A1330);display:flex;align-items:center;justify-content:center;font-weight:700;font-size:12px;">BZ</div>
          <span class="font-h" style="font-size:15px;font-weight:700;">Boteco do Zé</span>
        </div>
        <div style="width:34px;height:34px;border-radius:999px;background:#242424;display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:600;">Z</div>
      </div>
    """

    if is_tablet:
        nav_items = [
            ("home", "Dashboard", "grid"),
            ("events", "Eventos", "calendar"),
            ("artists", "Artistas", "mic"),
            ("profile", "Perfil", "store"),
        ]
        nav_html = ""
        for key, label, icon_name in nav_items:
            is_act = key == active
            bg = "#1DD75E" if is_act else "transparent"
            fg = "#0F0F0F" if is_act else "#A6A6A6"
            nav_html += f"""
              <div style="display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:12px;background:{bg};color:{fg};font-size:13px;font-weight:600;">
                {ico(icon_name, 18, fg)} {label}
              </div>
            """
        sidebar = f"""
          <div style="width:200px;background:#1C1C1C;border-right:1px solid #292929;padding:16px 12px;display:flex;flex-direction:column;flex-shrink:0;">
            <div style="display:flex;align-items:center;gap:10px;margin-bottom:22px;padding:0 4px;">
              <img src="{LOGO_ICON_URI}" style="width:36px;height:36px;border-radius:10px;background:#FFF;" />
              <div>
                <div class="font-h" style="font-size:14px;font-weight:700;line-height:1.1;">Agenda</div>
                <div style="font-size:11px;color:#A6A6A6;">de Boteco</div>
              </div>
            </div>
            <div style="display:flex;flex-direction:column;gap:4px;flex:1;">{nav_html}</div>
            <div style="margin-top:12px;height:40px;border-radius:12px;background:#1DD75E;color:#0F0F0F;display:flex;align-items:center;justify-content:center;gap:6px;font-size:13px;font-weight:700;">
              {ico('plus', 15, '#0F0F0F')} Novo evento
            </div>
          </div>
        """
        return f"""
          <div style="flex:1;display:flex;background:#0F0F0F;overflow:hidden;">
            {sidebar}
            <div style="flex:1;display:flex;flex-direction:column;min-width:0;overflow:hidden;">
              {topbar}
              <div style="flex:1;display:flex;flex-direction:column;overflow:hidden;">{body_html}</div>
            </div>
          </div>
        """

    def tab_slot(key: str, label: str, icon_name: str) -> str:
        c = "#1DD75E" if key == active else "#A6A6A6"
        return f"""
          <div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;color:{c};">
            {ico(icon_name, 20, c)}
            <span style="font-size:10px;font-weight:600;">{label}</span>
          </div>
        """

    bottom_bar = f"""
      <div style="height:64px;background:#171717;border-top:1px solid #292929;display:flex;align-items:center;padding:0 6px 4px;flex-shrink:0;">
        {tab_slot('home', 'Início', 'grid')}
        {tab_slot('events', 'Eventos', 'calendar')}
        <div style="width:62px;display:flex;justify-content:center;">
          <div style="width:52px;height:52px;border-radius:999px;background:#1DD75E;margin-top:-20px;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 22px rgba(29,215,94,0.4);">
            {ico('plus', 24, '#0F0F0F')}
          </div>
        </div>
        {tab_slot('artists', 'Artistas', 'mic')}
        {tab_slot('profile', 'Mais', 'more')}
      </div>
    """
    return f"""
      <div style="flex:1;display:flex;flex-direction:column;background:#0F0F0F;overflow:hidden;">
        {topbar}
        <div style="flex:1;display:flex;flex-direction:column;overflow:hidden;">{body_html}</div>
        {bottom_bar}
      </div>
    """


def panel_dashboard_body(is_tablet: bool) -> str:
    shortcuts = [
        ("calendar", "Eventos", "Crie e gerencie suas agendas", "Gerenciar eventos", False),
        ("store", "Perfil do bar", "Edite informações e mídia", "Editar perfil", False),
        ("chart", "Métricas", "Acompanhe visualizações e cliques", "Em breve", True),
    ]
    cards = "".join(
        f"""
        <div style="background:#171717;border:1px solid #292929;border-radius:16px;padding:16px;display:flex;flex-direction:column;gap:8px;">
          {ico(icon_name, 22, '#1DD75E')}
          <div class="font-h" style="font-size:16px;font-weight:700;">{title}</div>
          <div style="font-size:12px;color:#A6A6A6;flex:1;">{desc}</div>
          <div style="margin-top:4px;height:36px;border-radius:10px;border:1px solid #292929;background:#1C1C1C;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:600;color:{'#737373' if locked else '#FAFAFA'};opacity:{'0.65' if locked else '1'};">{cta}</div>
        </div>
        """
        for icon_name, title, desc, cta, locked in shortcuts
    )
    grid = "display:grid;grid-template-columns:repeat(3,1fr);gap:12px;" if is_tablet else "display:flex;flex-direction:column;gap:12px;"
    body = f"""
      <div style="padding:18px;display:flex;flex-direction:column;gap:16px;overflow:hidden;">
        <div style="border-radius:20px;background:linear-gradient(135deg,#1DD75E 0%,#19E6C4 100%);padding:22px;color:#0F0F0F;">
          <div style="width:56px;height:56px;border-radius:14px;background:#0F0F0F;color:#FAFAFA;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:20px;" class="font-h">BZ</div>
          <div class="font-h" style="font-size:24px;font-weight:700;margin-top:14px;line-height:1.15;">Bem-vindo, Boteco do Zé!</div>
          <div style="font-size:13px;line-height:1.45;margin-top:6px;max-width:440px;color:#0A2616;font-weight:500;">
            Seu painel está pronto. Cadastre o primeiro evento e apareça no feed dos amantes da noite.
          </div>
          <div style="margin-top:16px;display:inline-flex;align-items:center;gap:8px;background:#0F0F0F;color:#FAFAFA;padding:11px 18px;border-radius:12px;font-size:13px;font-weight:700;">
            {ico('plus', 14, '#FAFAFA')} Cadastrar primeiro evento
          </div>
        </div>
        <div style="{grid}">{cards}</div>
      </div>
    """
    return panel_shell("home", body, is_tablet)


def panel_events_body(is_tablet: bool) -> str:
    items = [
        ("Samba do Cais", "Hoje · 20h00", "Publicado", True, True, "linear-gradient(135deg,#7C2D5A,#2A1330)"),
        ("Quinta do Chope Artesanal", "Qui, 26 Nov · 18h30", "Publicado", True, False, "linear-gradient(135deg,#1B4A5C,#12202A)"),
        ("Rock na Varanda", "Sex, 27 Nov · 21h00", "Rascunho", False, False, "linear-gradient(135deg,#5A3B12,#22160A)"),
        ("Pagode de Domingo", "Dom, 29 Nov · 16h00", "Publicado", True, True, "linear-gradient(135deg,#15523B,#0D2820)"),
    ]
    shown = items if is_tablet else items[:2]
    cards = ""
    for name, when, status, published, series, bg in shown:
        b_bg = "rgba(29,215,94,0.18)" if published else "rgba(249,169,31,0.18)"
        b_fg = "#1DD75E" if published else "#F9A91F"
        series_b = '<span style="background:rgba(249,169,31,0.16);color:#F9A91F;padding:2px 8px;border-radius:999px;font-size:10px;font-weight:700;">Série</span>' if series else ""
        cards += f"""
          <div style="background:#171717;border:1px solid #292929;border-radius:16px;overflow:hidden;">
            <div style="height:102px;background:{bg};position:relative;padding:12px;">
              <span style="position:absolute;top:10px;right:10px;background:{b_bg};color:{b_fg};border:1px solid {b_fg}44;padding:3px 10px;border-radius:999px;font-size:11px;font-weight:700;">{status}</span>
            </div>
            <div style="padding:14px;">
              <div class="font-h" style="font-size:16px;font-weight:700;">{name}</div>
              <div style="display:flex;align-items:center;gap:8px;margin-top:4px;">
                <span style="font-size:12px;color:#A6A6A6;">{when}</span>
                {series_b}
              </div>
              <div style="margin-top:12px;padding-top:10px;border-top:1px solid #242424;display:flex;gap:8px;align-items:center;">
                <div style="flex:1;height:36px;border-radius:10px;background:#1DD75E;color:#0F0F0F;display:flex;align-items:center;justify-content:center;gap:6px;font-size:12px;font-weight:700;">
                  {ico('pencil', 13, '#0F0F0F')} Editar
                </div>
                <div style="width:36px;height:36px;border-radius:10px;background:#242424;display:flex;align-items:center;justify-content:center;">
                  {ico('eye', 15, '#FAFAFA' if published else '#666')}
                </div>
                <div style="width:36px;height:36px;border-radius:10px;background:#242424;display:flex;align-items:center;justify-content:center;">
                  {ico('trash', 15, '#F53D7A')}
                </div>
              </div>
            </div>
          </div>
        """
    grid = "display:grid;grid-template-columns:1fr 1fr;gap:14px;" if is_tablet else "display:flex;flex-direction:column;gap:14px;"
    body = f"""
      <div style="padding:18px;display:flex;flex-direction:column;gap:14px;overflow:hidden;">
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <div>
            <div class="font-h" style="font-size:20px;font-weight:700;">Eventos</div>
            <div style="font-size:12px;color:#A6A6A6;">Gerencie a programação do seu bar.</div>
          </div>
          <div style="background:#1DD75E;color:#0F0F0F;padding:9px 14px;border-radius:10px;font-size:12px;font-weight:700;display:flex;align-items:center;gap:6px;">
            {ico('plus', 13, '#0F0F0F')} Novo evento
          </div>
        </div>
        <div style="{grid}">{cards}</div>
      </div>
    """
    return panel_shell("events", body, is_tablet)


def panel_artists_body(is_tablet: bool) -> str:
    artists = [
        ("Grupo Samba de Raiz", "Florianópolis · Centro", "R$ 600–900", ["🥁 Pagode", "🎶 Samba"], "@sambaderaizsc"),
        ("Banda Retrovisor", "Lagoa da Conceição", "R$ 800–1.200", ["🎸 Rock", "🎤 MPB"], "@bandaretrovisor"),
        ("Duo Voz & Violão", "São José e Região", "R$ 450–700", ["🎤 MPB", "🤠 Sertanejo"], "@duovozviolao"),
        ("Trio Jazz da Ilha", "Trindade · Itacorubi", "R$ 750–1.100", ["🎷 Jazz", "🎺 Blues"], "@jazzdailha"),
    ]
    shown = artists if is_tablet else artists[:2]
    cards = ""
    for name, reg, price, styles, ig in shown:
        tags = "".join(f'<span style="background:#242424;color:#D4D4D4;padding:4px 10px;border-radius:999px;font-size:11px;">{s}</span>' for s in styles)
        cards += f"""
          <div style="background:#171717;border:1px solid #292929;border-radius:16px;padding:16px;">
            <div style="display:flex;justify-content:space-between;gap:10px;">
              <div>
                <div class="font-h" style="font-size:16px;font-weight:700;">{name}</div>
                <div style="font-size:12px;color:#A6A6A6;margin-top:3px;display:flex;align-items:center;gap:5px;">{ico('pin', 12, '#A6A6A6')} {reg}</div>
              </div>
              <span style="font-size:13px;font-weight:700;color:#1DD75E;white-space:nowrap;">{price}</span>
            </div>
            <div style="display:flex;gap:6px;margin-top:10px;">{tags}</div>
            <div style="margin-top:14px;padding-top:12px;border-top:1px solid #242424;display:flex;gap:8px;">
              <div style="flex:1;height:36px;border-radius:10px;background:#1DD75E;color:#0F0F0F;display:flex;align-items:center;justify-content:center;gap:6px;font-size:12px;font-weight:700;">
                {ico('whatsapp', 15, '#0F0F0F')} WhatsApp
              </div>
              <div style="flex:1;height:36px;border-radius:10px;border:1px solid #292929;background:#1C1C1C;color:#FAFAFA;display:flex;align-items:center;justify-content:center;gap:6px;font-size:12px;font-weight:600;">
                {ico('instagram', 14, '#FAFAFA')} {ig}
              </div>
            </div>
          </div>
        """
    grid = "display:grid;grid-template-columns:1fr 1fr;gap:14px;" if is_tablet else "display:flex;flex-direction:column;gap:14px;"
    body = f"""
      <div style="padding:18px;display:flex;flex-direction:column;gap:14px;overflow:hidden;">
        <div>
          <div class="font-h" style="font-size:20px;font-weight:700;">Artistas</div>
          <div style="font-size:12px;color:#A6A6A6;">Músicos que se cadastraram para tocar no seu bar.</div>
        </div>
        <div style="display:flex;gap:8px;">
          <div style="flex:1;height:40px;background:#242424;border-radius:12px;padding:0 12px;display:flex;align-items:center;gap:8px;color:#A6A6A6;font-size:12px;">{ico('search', 14, '#A6A6A6')} Buscar por nome…</div>
          <div style="width:130px;height:40px;background:#242424;border-radius:12px;padding:0 12px;display:flex;align-items:center;color:#FAFAFA;font-size:12px;font-weight:500;">Todos estilos ▾</div>
        </div>
        <div style="{grid}">{cards}</div>
      </div>
    """
    return panel_shell("artists", body, is_tablet)


def panel_profile_body(is_tablet: bool) -> str:
    def field(label: str, value: str) -> str:
        return f"""
          <div style="display:flex;flex-direction:column;gap:5px;">
            <span style="font-size:11px;font-weight:600;color:#A6A6A6;">{label}</span>
            <div style="background:#242424;border:1px solid #292929;border-radius:10px;padding:9px 12px;font-size:12px;color:#FAFAFA;">{value}</div>
          </div>
        """

    identidade = f"""
      <div style="background:#171717;border:1px solid #292929;border-radius:16px;padding:15px;display:flex;flex-direction:column;gap:10px;">
        <div class="font-h" style="font-size:15px;font-weight:700;">Identidade</div>
        {field("Nome do estabelecimento", "Boteco do Zé")}
        {field("Descrição", "Boteco tradicional com chope gelado, petiscos e roda de samba.")}
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;">
          {field("Ambiente", "Boteco")}
          {field("Faixa de preço", "$$ · Moderado")}
        </div>
      </div>
    """
    localizacao = f"""
      <div style="background:#171717;border:1px solid #292929;border-radius:16px;padding:15px;display:flex;flex-direction:column;gap:10px;">
        <div class="font-h" style="font-size:15px;font-weight:700;">Localização e contato</div>
        {field("Endereço", "Rua Lauro Linhares, 589 · Trindade")}
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;">
          {field("Cidade", "Florianópolis / SC")}
          {field("WhatsApp", "(48) 99999-0001")}
        </div>
        <div style="display:flex;align-items:center;justify-content:space-between;background:#242424;border:1px solid #292929;border-radius:10px;padding:10px 12px;">
          <div style="display:flex;align-items:center;gap:8px;font-size:12px;">{ico('pdf', 15, '#1DD75E')} Cardápio PDF enviado</div>
          <span style="font-size:11px;color:#1DD75E;font-weight:600;">Trocar</span>
        </div>
      </div>
    """
    grid = (
        f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;">{identidade}{localizacao}</div>'
        if is_tablet
        else f'<div style="display:flex;flex-direction:column;gap:12px;">{identidade}{localizacao}</div>'
    )
    body = f"""
      <div style="padding:18px;display:flex;flex-direction:column;gap:14px;overflow:hidden;">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;">
          <div style="min-width:0;flex:1;">
            <div class="font-h" style="font-size:{20 if is_tablet else 17}px;font-weight:700;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">Perfil do estabelecimento</div>
            <div style="font-size:12px;color:#A6A6A6;">Dados exibidos no app público.</div>
          </div>
          <div style="background:#1DD75E;color:#0F0F0F;padding:9px 14px;border-radius:10px;font-size:12px;font-weight:700;white-space:nowrap;flex-shrink:0;">Salvar</div>
        </div>
        {grid}
      </div>
    """
    return panel_shell("profile", body, is_tablet)


def build_screenshot_html(
    *,
    width: int,
    height: int,
    kicker: str,
    headline: str,
    subtitle: str,
    body_html: str,
    is_tablet: bool,
    is_landscape: bool,
    raw_image_uri: str | None = None,
) -> str:
    if raw_image_uri:
        screen_content = f'<img src="{raw_image_uri}" style="width:100%;height:100%;object-fit:cover;object-position:top center;display:block;" />'
    else:
        screen_content = body_html

    if is_landscape:
        scale = width / 1920.0
        content = f"""
        <div style="width:{width}px;height:{height}px;background:radial-gradient(circle at 18% 20%, rgba(29,215,94,0.22), transparent 46%), linear-gradient(155deg,#1B122B 0%,#0F0F0F 62%);display:flex;align-items:center;padding:{int(70*scale)}px;gap:{int(56*scale)}px;">
          <div style="width:36%;display:flex;flex-direction:column;gap:22px;">
            <img src="{LOGO_WHITE_URI}" style="width:170px;height:auto;align-self:flex-start;" />
            <div style="display:inline-flex;width:fit-content;padding:8px 16px;border-radius:999px;background:rgba(29,215,94,0.14);border:1px solid rgba(29,215,94,0.35);color:#1DD75E;font-size:18px;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;">{kicker}</div>
            <h1 class="font-h" style="font-size:62px;font-weight:700;line-height:1.06;letter-spacing:-0.02em;color:#FAFAFA;">{headline}</h1>
            <p style="font-size:25px;line-height:1.45;color:#B8B8C2;">{subtitle}</p>
          </div>
          <div style="flex:1;height:100%;display:flex;align-items:center;justify-content:center;">
            <div style="width:1060px;height:780px;border-radius:36px;border:10px solid #2A2A32;background:#0F0F0F;box-shadow:0 40px 90px rgba(0,0,0,0.75);overflow:hidden;display:flex;flex-direction:column;transform:scale({1.02*scale});">
              {screen_content}
            </div>
          </div>
        </div>
        """
    elif is_tablet:
        content = f"""
        <div style="width:{width}px;height:{height}px;background:radial-gradient(circle at 50% 8%, rgba(29,215,94,0.24), transparent 42%), linear-gradient(165deg,#1B122B 0%,#0F0F0F 58%);display:flex;flex-direction:column;align-items:center;padding:120px 110px 0;">
          <div style="display:flex;flex-direction:column;align-items:center;text-align:center;gap:24px;max-width:1600px;">
            <div style="display:inline-flex;padding:10px 24px;border-radius:999px;background:rgba(29,215,94,0.14);border:1px solid rgba(29,215,94,0.35);color:#1DD75E;font-size:28px;font-weight:700;letter-spacing:0.08em;text-transform:uppercase;">{kicker}</div>
            <h1 class="font-h" style="font-size:108px;font-weight:700;line-height:1.04;letter-spacing:-0.025em;color:#FAFAFA;">{headline}</h1>
            <p style="font-size:40px;line-height:1.4;color:#B8B8C2;max-width:1400px;">{subtitle}</p>
          </div>
          <div style="margin-top:84px;flex:1;width:100%;display:flex;justify-content:center;align-items:flex-start;">
            <div style="width:940px;height:1020px;border-radius:42px;border:12px solid #2C2C34;background:#0F0F0F;box-shadow:0 50px 120px rgba(0,0,0,0.8);overflow:hidden;display:flex;flex-direction:column;transform:scale(1.88);transform-origin:top center;">
              {screen_content}
            </div>
          </div>
        </div>
        """
    else:
        tall = height > 2200
        pad_top = 135 if tall else 72
        h1_size = 86 if tall else 64
        sub_size = 34 if tall else 26
        kicker_size = 24 if tall else 18
        frame_w = 420
        frame_h = 840 if tall else 760
        frame_scale = 2.48 if tall else 1.88
        gap_top = 80 if tall else 44
        notch = (
            ""
            if raw_image_uri
            else '<div style="height:26px;background:#0F0F0F;display:flex;align-items:center;justify-content:center;flex-shrink:0;"><div style="width:94px;height:16px;border-radius:999px;background:#1F1F24;"></div></div>'
        )
        content = f"""
        <div style="width:{width}px;height:{height}px;background:radial-gradient(circle at 50% 6%, rgba(29,215,94,0.24), transparent 44%), linear-gradient(165deg,#1B122B 0%,#0F0F0F 58%);display:flex;flex-direction:column;align-items:center;padding:{pad_top}px 64px 0;">
          <div style="display:flex;flex-direction:column;align-items:center;text-align:center;gap:{22 if tall else 14}px;">
            <div style="display:inline-flex;padding:{'10px 22px' if tall else '7px 16px'};border-radius:999px;background:rgba(29,215,94,0.14);border:1px solid rgba(29,215,94,0.35);color:#1DD75E;font-size:{kicker_size}px;font-weight:700;letter-spacing:0.08em;text-transform:uppercase;">{kicker}</div>
            <h1 class="font-h" style="font-size:{h1_size}px;font-weight:700;line-height:1.05;letter-spacing:-0.025em;color:#FAFAFA;">{headline}</h1>
            <p style="font-size:{sub_size}px;line-height:1.38;color:#B8B8C2;max-width:{1100 if tall else 860}px;">{subtitle}</p>
          </div>
          <div style="margin-top:{gap_top}px;flex:1;width:100%;display:flex;justify-content:center;align-items:flex-start;">
            <div style="width:{frame_w}px;height:{frame_h}px;border-radius:46px;border:11px solid #2C2C34;background:#0F0F0F;box-shadow:0 40px 100px rgba(0,0,0,0.85);overflow:hidden;display:flex;flex-direction:column;position:relative;transform:scale({frame_scale});transform-origin:top center;">
              {notch}
              {screen_content}
            </div>
          </div>
        </div>
        """

    return f"<!doctype html><html lang='pt-BR'><head><meta charset='utf-8'><style>{COMMON_CSS}</style></head><body>{content}</body></html>"


def build_feature_graphic_html(app_label: str, headline: str, pills: list[str]) -> str:
    pills_html = "".join(
        f'<span style="background:rgba(29,215,94,0.14);border:1px solid rgba(29,215,94,0.35);color:#1DD75E;padding:8px 16px;border-radius:999px;font-size:15px;font-weight:700;">{p}</span>'
        for p in pills
    )
    badge = (
        f'<div style="display:inline-flex;padding:6px 14px;border-radius:999px;background:#1DD75E;color:#0F0F0F;font-size:13px;font-weight:800;letter-spacing:0.08em;text-transform:uppercase;margin-bottom:14px;">{app_label}</div>'
        if app_label
        else ""
    )
    return f"""<!doctype html><html lang='pt-BR'><head><meta charset='utf-8'><style>{COMMON_CSS}</style></head><body>
      <div style="width:1024px;height:500px;background:radial-gradient(circle at 22% 50%, rgba(29,215,94,0.22), transparent 52%), radial-gradient(circle at 82% 20%, rgba(249,169,31,0.14), transparent 45%), linear-gradient(145deg,#1B122B 0%,#0F0F0F 65%);display:flex;align-items:center;justify-content:center;padding:56px 76px;gap:56px;">
        <img src="{LOGO_WHITE_URI}" style="width:270px;height:auto;flex-shrink:0;" />
        <div style="display:flex;flex-direction:column;align-items:flex-start;">
          {badge}
          <h1 class="font-h" style="font-size:40px;font-weight:700;line-height:1.12;letter-spacing:-0.02em;color:#FAFAFA;max-width:540px;">{headline}</h1>
          <div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:22px;">{pills_html}</div>
        </div>
      </div>
    </body></html>"""


def render_html_to_png(html: str, out_path: Path, width: int, height: int) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmpdir:
        html_file = Path(tmpdir) / "page.html"
        raw_png = Path(tmpdir) / "raw.png"
        html_file.write_text(html, encoding="utf-8")
        profile_dir = Path(tmpdir) / "chrome-profile"
        cmd = [
            CHROME_BIN,
            "--headless=new",
            "--disable-gpu",
            "--no-first-run",
            "--no-default-browser-check",
            f"--user-data-dir={profile_dir}",
            "--hide-scrollbars",
            "--force-device-scale-factor=1",
            f"--window-size={width},{height}",
            f"--screenshot={raw_png}",
            f"file://{html_file}",
        ]
        subprocess.run(cmd, check=True, timeout=30, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        with Image.open(raw_png) as img:
            rgb = img.convert("RGB")
            if rgb.size != (width, height):
                rgb = rgb.resize((width, height), Image.Resampling.LANCZOS)
            rgb.save(out_path, format="PNG", optimize=True)


def generate_play_icon(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as img:
        rgba = img.convert("RGBA").resize((512, 512), Image.Resampling.LANCZOS)
        rgba.save(dst, format="PNG", optimize=True)


def find_raw_capture(app_slug: str, idx: int, is_tablet: bool) -> str | None:
    raw_dir = OUT_ROOT / app_slug / "raw"
    candidates = [
        raw_dir / f"tablet-0{idx}.png" if is_tablet else raw_dir / f"phone-0{idx}.png",
        raw_dir / f"0{idx}.png",
    ]
    for path in candidates:
        if path.exists():
            return img_data_uri(path)
    return None


def main() -> None:
    jobs: list[tuple[str, Path, int, int]] = []

    for app_slug in ("agenda-de-boteco", "agenda-de-boteco-painel"):
        for sub in ("play-store/screenshots-celular", "play-store/screenshots-tablet", "app-store/iphone-6.9", "app-store/ipad-13"):
            target_dir = OUT_ROOT / app_slug / sub
            if target_dir.exists():
                shutil.rmtree(target_dir)

    generate_play_icon(ICON_MOBILE_PATH, OUT_ROOT / "agenda-de-boteco/play-store/icone-512x512.png")
    generate_play_icon(ICON_CLIENT_PATH, OUT_ROOT / "agenda-de-boteco-painel/play-store/icone-512x512.png")

    jobs.append((
        build_feature_graphic_html(
            "",
            "Bares, botecos e música ao vivo perto de você",
            ["Semáforo ao vivo", "100% gratuito", "Sem anúncios"],
        ),
        OUT_ROOT / "agenda-de-boteco/play-store/grafico-destaque-1024x500.png",
        1024,
        500,
    ))
    jobs.append((
        build_feature_graphic_html(
            "Painel do Estabelecimento",
            "Divulgue sua agenda e encha o seu bar",
            ["Publique em minutos", "Artistas locais", "Perfil completo"],
        ),
        OUT_ROOT / "agenda-de-boteco-painel/play-store/grafico-destaque-1024x500.png",
        1024,
        500,
    ))

    targets = [
        ("play-store/screenshots-celular", 1080, 1920, False, False),
        ("play-store/screenshots-tablet", 1920, 1200, True, True),
        ("app-store/iphone-6.9", 1320, 2868, False, False),
        ("app-store/ipad-13", 2064, 2752, True, False),
    ]

    consumer_screens = [
        ("01-feed-eventos.png", "Agenda de Boteco", "Descubra o que tá rolando hoje", "Shows, samba, rock e botecos com semáforo em tempo real.", consumer_feed_body),
        ("02-filtros-inteligentes.png", "Filtros de verdade", "Filtre pelo som e pelo clima", "Estilo musical, cidade, distância, pet friendly e aberto agora.", consumer_filters_body),
        ("03-mapa-bares.png", "Perto de você", "Ache botecos no mapa agora", "Veja os bares da cidade, nota e se a porta está aberta.", consumer_map_body),
        ("04-detalhe-evento.png", "Direto ao ponto", "Tudo na palma da mão", "Data, horário, entrada, promoção, rota e página do bar.", consumer_detail_body),
    ]

    panel_screens = [
        ("01-dashboard-painel.png", "Bares - Agenda de Boteco", "Gerencie seu bar na palma da mão", "Tudo o que você precisa para divulgar sua casa em um só lugar.", panel_dashboard_body),
        ("02-gerenciar-eventos.png", "Agenda em minutos", "Publique e edite seus eventos", "Crie atrações recorrentes e controle o que vai ao ar no app.", panel_events_body),
        ("03-artistas-musicos.png", "Conexão com músicos", "Encontre artistas da sua região", "Filtre por estilo, cachê e chame direto no WhatsApp.", panel_artists_body),
        ("04-perfil-bar.png", "Vitrine da sua casa", "Atualize perfil e cardápio", "Edite fotos, horários, WhatsApp e cardápio em PDF em segundos.", panel_profile_body),
    ]

    for app_slug, screens in [("agenda-de-boteco", consumer_screens), ("agenda-de-boteco-painel", panel_screens)]:
        for folder, w, h, is_tab, is_land in targets:
            for idx, (fname, kicker, headline, sub, builder) in enumerate(screens, start=1):
                raw_uri = find_raw_capture(app_slug, idx, is_tab)
                html = build_screenshot_html(
                    width=w,
                    height=h,
                    kicker=kicker,
                    headline=headline,
                    subtitle=sub,
                    body_html=builder(is_tab),
                    is_tablet=is_tab,
                    is_landscape=is_land,
                    raw_image_uri=raw_uri,
                )
                jobs.append((html, OUT_ROOT / app_slug / folder / fname, w, h))

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        futs = [pool.submit(render_html_to_png, html, path, w, h) for html, path, w, h in jobs]
        for fut in concurrent.futures.as_completed(futs):
            fut.result()

    print(f"Generated {len(jobs) + 2} store assets successfully.")


if __name__ == "__main__":
    main()
