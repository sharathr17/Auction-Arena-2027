import html
import json
from typing import Dict, List, Optional, Tuple

from .config import SITE_NAME, SITE_URL
from .seed_data import FRANCHISES, RAW_PLAYERS, TEAM_IDS


def _esc(val: str) -> str:
    return html.escape(str(val), quote=True)


def _render_layout(
    *,
    path: str,
    title: str,
    description: str,
    h1: str,
    body_html: str,
    breadcrumbs: Optional[List[Tuple[str, str]]] = None,
    schemas: Optional[List[Dict]] = None,
    noindex: bool = False,
    include_app_js: bool = False,
) -> str:
    canonical = f"{SITE_URL}{path}"
    og_image = f"{SITE_URL}/static/og-image.png"
    og_alt = "Auction Arena 2027: Mega Auction, Live T20 Match Engine, and Multi-Season Career preview"

    schema_list: List[Dict] = list(schemas or [])
    if breadcrumbs:
        schema_list.append({
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": idx + 1,
                    "name": label,
                    "item": f"{SITE_URL}{href}",
                }
                for idx, (label, href) in enumerate(breadcrumbs)
            ],
        })

    schema_tags = "\n  ".join(
        f'<script type="application/ld+json">{json.dumps(s, separators=(",", ":"))}</script>'
        for s in schema_list
    )

    nav_items = [
        ("/", "Home"),
        ("/play", "Play Simulator"),
        ("/teams", "Franchises & Stadiums"),
        ("/rules", "Game Rules"),
        ("/about", "About & Studio"),
    ]
    nav_html = "".join(
        f'<a href="{href}" class="site-link {"active" if path == href else ""}">{_esc(label)}</a>'
        for href, label in nav_items
    )

    bc_html = ""
    if breadcrumbs:
        parts = []
        for idx, (label, href) in enumerate(breadcrumbs):
            if idx == len(breadcrumbs) - 1:
                parts.append(f'<span aria-current="page" class="text-white font-medium">{_esc(label)}</span>')
            else:
                parts.append(f'<a href="{href}">{_esc(label)}</a><span aria-hidden="true">/</span>')
        bc_html = f'<nav aria-label="Breadcrumb" class="breadcrumbs">{"".join(parts)}</nav>'

    robots_meta = '<meta name="robots" content="noindex, follow" />' if noindex else '<meta name="robots" content="index, follow" />'
    app_script = '<script src="/static/app.js" defer></script>' if include_app_js else ""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <title>{_esc(title)}</title>
  <meta name="description" content="{_esc(description)}" />
  {robots_meta}
  <link rel="canonical" href="{_esc(canonical)}" />
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <link rel="alternate icon" href="/favicon.ico" />
  <link rel="manifest" href="/manifest.webmanifest" />
  <link rel="apple-touch-icon" href="/static/icon-192.png" />
  <meta name="theme-color" content="#101114" />
  <meta name="mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent" />
  <meta name="apple-mobile-web-app-title" content="IPL Dynasty 2" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="{_esc(SITE_NAME)}" />
  <meta property="og:title" content="{_esc(title)}" />
  <meta property="og:description" content="{_esc(description)}" />
  <meta property="og:url" content="{_esc(canonical)}" />
  <meta property="og:image" content="{_esc(og_image)}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="{_esc(og_alt)}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{_esc(title)}" />
  <meta name="twitter:description" content="{_esc(description)}" />
  <meta name="twitter:image" content="{_esc(og_image)}" />
  <meta name="twitter:image:alt" content="{_esc(og_alt)}" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="/static/styles.css" />
  <link rel="stylesheet" href="/static/premium.css" />
  {schema_tags}
</head>
<body class="min-h-screen flex flex-col">
  <header class="site-header">
    <div class="site-nav-inner">
      <a href="/" class="flex items-center gap-2.5">
        <span class="aa-logo-badge" style="width:38px;height:38px;"><img src="/static/logo.png" alt="Auction Arena 2027 shield logo" width="32" height="32" /></span>
        <span class="font-bold text-white tracking-tight text-sm sm:text-base">{_esc(SITE_NAME)}</span>
      </a>
      <nav aria-label="Primary Navigation" class="site-links">
        {nav_html}
      </nav>
    </div>
  </header>

  {bc_html}

  <main class="max-w-7xl mx-auto w-full px-4 py-6 flex-1 {'aa-play-shell' if include_app_js else ''}">
    <div class="mb-6 aa-play-hero-wrap">
      <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight">{_esc(h1)}</h1>
    </div>
    {body_html}
  </main>

  <footer class="site-footer">
    <div class="max-w-7xl mx-auto flex flex-wrap items-center justify-between gap-4">
      <div class="flex items-center gap-2.5">
        <span class="aa-logo-badge" style="width:34px;height:34px;"><img src="/static/logo.png" alt="Auction Arena 2027" width="28" height="28" /></span>
        <span><strong class="text-slate-200">{_esc(SITE_NAME)}</strong> | Auction Arena Studio, Bengaluru, Karnataka, India.</span>
      </div>
      <div class="flex flex-wrap gap-4">
        <a href="/play">Launch Game</a>
        <a href="/teams">Franchises</a>
        <a href="/rules">Rules</a>
        <a href="/about">About</a>
        <a href="/terms">Terms of Service</a>
        <a href="/privacy">Privacy Policy</a>
        <a href="/sitemap.xml">Sitemap</a>
        <a href="/robots.txt">Robots</a>
        <a href="/llms.txt">LLMs.txt</a>
      </div>
    </div>
  </footer>
  {app_script}
</body>
</html>"""


def render_home_page() -> str:
    game_schema = {
        "@context": "https://schema.org",
        "@type": "VideoGame",
        "name": SITE_NAME,
        "url": f"{SITE_URL}/",
        "image": f"{SITE_URL}/static/og-image.png",
        "description": "Build your squad, own the arena, and create your T20 cricket dynasty in Auction Arena 2027 across Rs 150 Cr Mega Auctions, live matches, and unlimited off-seasons.",
        "genre": ["Sports", "Strategy", "Simulation"],
        "applicationCategory": "GameApplication",
        "operatingSystem": "Web Browser",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"},
    }
    sample_players = sorted(RAW_PLAYERS, key=lambda x: x["ovr"], reverse=True)[:8]
    sample_rows = "".join(
        f"""
        <tr class="aa-tr">
          <td class="py-3 px-2 font-mono aa-ice font-bold">#{idx:02d}</td>
          <td class="py-3 px-2 font-semibold aa-white">{_esc(p['name'])}</td>
          <td class="py-3 px-2 font-mono aa-white">{_esc(p['role'])}</td>
          <td class="py-3 px-2 font-mono font-bold aa-ice">{p['ovr']}</td>
          <td class="py-3 px-2 font-mono aa-grey">{p['bat']} / {p['bowl']}</td>
          <td class="py-3 px-2 font-mono aa-emerald">Rs {p['basePrice']} L</td>
        </tr>
        """
        for idx, p in enumerate(sample_players, start=1)
    )
    team_cards = "".join(
        f"""
        <a href="/play" class="aa-team-card flex items-center gap-3 transition hover:-translate-y-0.5" style="border-left: 4px solid {FRANCHISES[tid]['color']};">
          <img src="/static/teams/{tid}.png" alt="{_esc(FRANCHISES[tid]['name'])} crest" width="44" height="44" class="shrink-0 object-contain" style="width:44px;height:44px;" />
          <div class="min-w-0 flex-1">
            <div class="flex items-center justify-between gap-2 mb-1">
              <span class="text-[11px] font-extrabold px-2 py-0.5 rounded-full text-white" style="background:{FRANCHISES[tid]['color']};">{tid}</span>
              <span class="text-[11px] font-mono aa-ice font-semibold">AVG {FRANCHISES[tid]['ground']['avg1st']}</span>
            </div>
            <div class="text-sm font-bold aa-white truncate">{_esc(FRANCHISES[tid]['name'])}</div>
            <div class="text-xs aa-grey truncate mt-0.5">{_esc(FRANCHISES[tid]['ground']['city'])} · Chase {FRANCHISES[tid]['ground']['chaseWin']}%</div>
          </div>
        </a>
        """
        for tid in TEAM_IDS
    )

    body = f"""
    <style>
      .aa-white {{ color: #F4F5F7; }}
      .aa-grey {{ color: #858B95; }}
      .aa-ice {{ color: #B8F3E6; }}
      .aa-emerald {{ color: #45B58A; font-weight: 700; }}
      .aa-hero-panel {{
        background: #1B1D23;
        border: 1px solid #30343C;
        border-radius: 20px;
        padding: 20px;
        box-shadow: 0 16px 40px rgba(0, 0, 0, 0.45);
      }}
      @media (min-width: 640px) {{
        .aa-hero-panel {{ padding: 32px; }}
      }}
      .aa-tagline {{
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 6px 12px;
        border-radius: 9999px;
        background: #101114;
        border: 1px solid #30343C;
        color: #B8F3E6;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
      }}
      .aa-hero-title {{
        font-family: 'Space Grotesk', sans-serif;
        font-size: 2rem;
        line-height: 1.08;
        font-weight: 700;
        color: #F4F5F7;
        letter-spacing: -0.025em;
      }}
      @media (min-width: 640px) {{
        .aa-hero-title {{ font-size: 2.85rem; }}
      }}
      .aa-cta-primary {{
        display: inline-flex;
        align-items: center;
        justify-content: center;
        min-height: 52px;
        padding: 0 24px;
        border-radius: 14px;
        background: #B8F3E6;
        color: #101114 !important;
        font-weight: 800;
        font-size: 0.92rem;
        white-space: nowrap;
        transition: opacity 160ms ease, transform 160ms ease;
      }}
      .aa-cta-primary:hover {{ opacity: 0.92; transform: translateY(-1px); }}
      .aa-cta-secondary {{
        display: inline-flex;
        align-items: center;
        justify-content: center;
        min-height: 52px;
        padding: 0 22px;
        border-radius: 14px;
        background: #101114;
        color: #F4F5F7 !important;
        border: 1px solid #30343C;
        font-weight: 700;
        font-size: 0.92rem;
        white-space: nowrap;
      }}
      .aa-cta-secondary:hover {{ border-color: #B8F3E6; }}
      .aa-stage-box {{
        background: #101114;
        border: 1px solid #30343C;
        border-radius: 16px;
        padding: 16px;
      }}
      .aa-feed-row {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 8px;
        padding: 10px 0;
        border-bottom: 1px solid #30343C;
        font-size: 0.8rem;
      }}
      .aa-feed-row:last-child {{ border-bottom: 0; padding-bottom: 0; }}
      .aa-card {{
        background: #1B1D23;
        border: 1px solid #30343C;
        border-radius: 16px;
        padding: 16px;
      }}
      .aa-team-card {{
        background: #101114;
        border: 1px solid #30343C;
        border-radius: 14px;
        padding: 14px;
      }}
      .aa-loop-grid {{
        display: grid;
        grid-template-columns: 1fr;
        gap: 16px;
      }}
      @media (min-width: 768px) {{
        .aa-loop-grid {{ grid-template-columns: repeat(3, minmax(0, 1fr)); }}
      }}
      .aa-tr {{ border-bottom: 1px solid #30343C; }}
      .aa-tr:hover {{ background: rgba(184, 243, 230, 0.04); }}
    </style>

    <!-- Mobile-First Hero -->
    <section class="aa-hero-panel mb-6">
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-center">
        <div class="lg:col-span-7 space-y-4">
          <div class="aa-tagline">
            <span>Season 2027</span>
            <span class="aa-grey">·</span>
            <span>Mobile-First Franchise Sim</span>
          </div>
          <h2 class="aa-hero-title">
            BUILD YOUR SQUAD.<br />
            <span class="aa-ice">OWN THE ARENA.</span><br />
            CREATE YOUR DYNASTY.
          </h2>
          <p class="text-sm sm:text-base aa-grey leading-relaxed max-w-xl">
            Take charge of one of six T20 franchises with a <strong class="aa-white">Rs 150 Cr purse</strong>, outbid five rival AI War Rooms across <strong class="aa-white">{len(RAW_PLAYERS)} players</strong>, and command every ball under floodlights.
          </p>
          <div class="flex flex-wrap gap-3 pt-1">
            <a href="/play" class="aa-cta-primary">Enter Arena →</a>
            <a href="/teams" class="aa-cta-secondary">Explore 6 Franchises</a>
          </div>
          <div class="grid grid-cols-3 gap-3 pt-3 border-t aa-border-steel max-w-md tabular-nums">
            <div>
              <div class="text-xl font-bold aa-white font-mono">06</div>
              <div class="text-[11px] aa-grey">Franchises</div>
            </div>
            <div>
              <div class="text-xl font-bold aa-ice font-mono">{len(RAW_PLAYERS)}</div>
              <div class="text-[11px] aa-grey">Auction Pool</div>
            </div>
            <div>
              <div class="text-xl font-bold aa-white font-mono">Rs 150 Cr</div>
              <div class="text-[11px] aa-grey">Purse Cap</div>
            </div>
          </div>
        </div>

        <div class="lg:col-span-5">
          <div class="aa-stage-box space-y-4">
            <div class="flex items-center justify-between gap-3">
              <div class="flex items-center gap-3">
                <span class="aa-logo-badge" style="width:48px;height:48px;">
                  <img src="/static/logo.png" alt="Auction Arena 2027 Logo" width="42" height="42" />
                </span>
                <div>
                  <div class="text-sm font-bold aa-white">Auction Arena 2027</div>
                  <div class="text-[11px] font-mono aa-ice">WAR ROOM · LIVE ENGINE</div>
                </div>
              </div>
              <span class="px-2.5 py-1 rounded-full text-[10px] font-mono font-bold" style="background:rgba(184,243,230,0.14);color:#B8F3E6;border:1px solid rgba(184,243,230,0.35);">S2027</span>
            </div>

            <div>
              <div class="aa-feed-row">
                <span class="aa-white font-medium">Marquee Lot #01 · Jasprit Bumrah</span>
                <span class="font-mono aa-ice font-bold">Rs 2.00 Cr</span>
              </div>
              <div class="aa-feed-row">
                <span class="aa-white font-medium">AI War Room · 5 Rival Bidders</span>
                <span class="font-mono aa-emerald">Active</span>
              </div>
              <div class="aa-feed-row">
                <span class="aa-white font-medium">T20 Engine · Impact Sub &amp; Super Over</span>
                <span class="font-mono aa-grey">120 Balls</span>
              </div>
              <div class="aa-feed-row">
                <span class="aa-white font-medium">Off-Season · Retentions &amp; Trades</span>
                <span class="font-mono aa-white font-semibold">Unlimited</span>
              </div>
            </div>

            <a href="/play" class="aa-cta-primary w-full text-center">Launch War Room →</a>
          </div>
        </div>
      </div>
    </section>

    <!-- 3-Step Dynasty Loop -->
    <section class="aa-loop-grid mb-6">
      <div class="aa-card">
        <div class="text-xs font-mono font-bold aa-ice mb-1">01 · MEGA AUCTION</div>
        <h3 class="text-base font-bold aa-white mb-1.5">Outbid 5 Rival War Rooms</h3>
        <p class="text-xs aa-grey leading-relaxed">
          Dynamic bid tiers from Rs 5L to Rs 50L, 4-coach valuations, Auto-Run ticker, Watchlist, and strict 22-player / 8-overseas rules.
        </p>
      </div>
      <div class="aa-card">
        <div class="text-xs font-mono font-bold aa-ice mb-1">02 · MATCH CENTRE</div>
        <h3 class="text-base font-bold aa-white mb-1.5">Command Every Over Live</h3>
        <p class="text-xs aa-grey leading-relaxed">
          Dark floodlit stadium SVG, tactical bottom sheet, Playing XI builder, Impact Sub, Super Overs, and Wagon Wheel analytics.
        </p>
      </div>
      <div class="aa-card">
        <div class="text-xs font-mono font-bold aa-ice mb-1">03 · DYNASTY HUB</div>
        <h3 class="text-base font-bold aa-white mb-1.5">Retain, Trade &amp; Repeat</h3>
        <p class="text-xs aa-grey leading-relaxed">
          2:1 Treasury conversion, AI Release Advisor, player loans and swaps, MVP OVR growth, and Hall of Fame records.
        </p>
      </div>
    </section>

    <!-- 6 Franchises -->
    <section class="aa-card mb-6">
      <div class="flex flex-wrap items-center justify-between gap-2 mb-4">
        <h2 class="text-lg font-bold aa-white">6 Franchises Competing in Season 2027</h2>
        <a href="/teams" class="text-xs font-bold aa-ice hover:underline">View Ground Ratings →</a>
      </div>
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
        {team_cards}
      </div>
    </section>

    <!-- Marquee Player Pool + Official Arena Preview -->
    <section class="grid grid-cols-1 lg:grid-cols-12 gap-6">
      <div class="lg:col-span-7 aa-card space-y-4">
        <div class="flex flex-wrap items-center justify-between gap-2">
          <h2 class="text-lg font-bold aa-white">Top Marquee Player Pool</h2>
          <a href="/play" class="text-xs aa-ice font-bold hover:underline">Open 200-player auction →</a>
        </div>
        <div class="overflow-x-auto">
          <table class="w-full text-xs text-left tabular-nums">
            <thead>
              <tr class="border-b aa-border-steel aa-grey font-mono uppercase">
                <th class="py-2 px-2">Rank</th>
                <th class="py-2 px-2">Player</th>
                <th class="py-2 px-2">Role</th>
                <th class="py-2 px-2">OVR</th>
                <th class="py-2 px-2">BAT / BOWL</th>
                <th class="py-2 px-2">Base</th>
              </tr>
            </thead>
            <tbody>
              {sample_rows}
            </tbody>
          </table>
        </div>
      </div>

      <div class="lg:col-span-5 aa-card flex flex-col justify-between gap-4">
        <div class="flex items-center justify-between gap-2">
          <div class="flex items-center gap-2.5">
            <span class="aa-logo-badge" style="width:36px;height:36px;"><img src="/static/logo.png" alt="Auction Arena 2027" width="30" height="30" /></span>
            <h2 class="text-lg font-bold aa-white">Official Arena Preview</h2>
          </div>
          <span class="px-2.5 py-0.5 rounded-full text-[11px] font-bold" style="background:#101114;color:#B8F3E6;border:1px solid #30343C;">SEASON 2027</span>
        </div>
        <img src="/static/og-image.png"
             alt="Auction Arena 2027 preview showing Mega Auction, Live T20 Engine, and 200 players"
             width="1200" height="630"
             class="w-full rounded-xl border aa-border-steel" style="height:auto;" />
        <a href="/play" class="aa-cta-primary w-full text-center">Play Auction Arena 2027 →</a>
      </div>
    </section>
    """

    return _render_layout(
        path="/",
        title="Auction Arena 2027 | Build Your Squad. Own the Arena. Create Your Dynasty.",
        description="Build your squad, own the arena, and create your T20 franchise dynasty in Auction Arena 2027 across Rs 150 Cr Mega Auctions, 200 players, and live floodlit matches.",
        h1="Auction Arena 2027 | Mobile-First T20 Dynasty Simulator",
        body_html=body,
        schemas=[game_schema],
    )


def render_play_page() -> str:
    app_schema = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": SITE_NAME,
        "url": f"{SITE_URL}/play",
        "applicationCategory": "GameApplication",
        "operatingSystem": "All",
    }
    body = """
    <p class="text-sm text-slate-400 mb-4 aa-play-intro">
      Sign in, create a franchise or continue a saved dynasty, and manage every auction lot, match over, and off-season trade.
      Need a refresher? Check the <a href="/rules" class="aa-text-neon hover:underline font-medium">Game Rules</a> or <a href="/teams" class="aa-text-neon hover:underline font-medium">Franchises &amp; Stadiums</a>.
    </p>
    <div id="toast-container" class="fixed top-4 right-4 z-50 flex flex-col gap-2 max-w-sm pointer-events-none"></div>
    <div id="global-loading" class="hidden fixed inset-0 z-50 aa-loader-backdrop items-center justify-center">
      <div class="aa-loader-card" aria-busy="true" aria-label="Loading">
        <div class="aa-loader-ring">
          <div class="aa-loader-spinner"></div>
          <span class="aa-logo-badge" style="width:52px;height:52px;border-radius:14px !important;">
            <img src="/static/logo.png" alt="Auction Arena 2027" width="42" height="42" />
          </span>
        </div>
        <div>
          <div class="text-[10px] font-mono uppercase tracking-[0.18em] aa-ice">Season 2027 · War Room</div>
          <div class="text-base font-extrabold text-white tracking-tight mt-1">SYNCING ARENA</div>
        </div>
        <div class="aa-loader-track"><div class="aa-loader-bar"></div></div>
      </div>
    </div>
    <div id="app-root" class="min-h-screen flex flex-col items-center justify-center py-8">
      <div class="aa-loader-card aa-splash-stage" aria-busy="true" aria-label="Loading Auction Arena 2027">
        <div class="aa-loader-ring">
          <div class="aa-loader-spinner"></div>
          <span class="aa-logo-badge" style="width:54px;height:54px;border-radius:14px !important;">
            <img src="/static/logo.png" alt="Auction Arena 2027" width="44" height="44" />
          </span>
        </div>
        <div>
          <div class="text-[10px] font-mono uppercase tracking-[0.18em] aa-ice">Auction Arena 2027</div>
          <div class="text-xl font-extrabold text-white tracking-tight mt-1">PREPARING THE ARENA</div>
          <p class="text-xs text-slate-400 mt-1">Loading 200-player pool, 6 franchises &amp; match engine...</p>
        </div>
        <div class="aa-team-strip-6 w-full py-2 px-2 rounded-xl" style="background:#101114;border:1px solid #30343C;">
          <img src="/static/teams/BLR.png" width="24" height="24" alt="BLR" class="mx-auto object-contain" />
          <img src="/static/teams/MUM.png" width="24" height="24" alt="MUM" class="mx-auto object-contain" />
          <img src="/static/teams/DEL.png" width="24" height="24" alt="DEL" class="mx-auto object-contain" />
          <img src="/static/teams/CHE.png" width="24" height="24" alt="CHE" class="mx-auto object-contain" />
          <img src="/static/teams/HYD.png" width="24" height="24" alt="HYD" class="mx-auto object-contain" />
          <img src="/static/teams/KOL.png" width="24" height="24" alt="KOL" class="mx-auto object-contain" />
        </div>
        <div class="aa-loader-track"><div class="aa-loader-bar"></div></div>
      </div>
    </div>
    """
    return _render_layout(
        path="/play",
        title=f"Play {SITE_NAME} | Live Auction & T20 Match Simulator",
        description="Launch your Auction Arena 2027 session: sign in or play as guest, bid in the live auction, and simulate T20 matches ball-by-ball.",
        h1="Franchise War Room & Live Simulator",
        body_html=body,
        breadcrumbs=[("Home", "/"), ("Play Simulator", "/play")],
        schemas=[app_schema],
        include_app_js=True,
    )


def render_teams_page() -> str:
    cards = []
    for tid in TEAM_IDS:
        f = FRANCHISES[tid]
        g = f["ground"]
        wr = f["warRoom"]
        cards.append(f"""
        <article class="panel p-5 space-y-3" style="border-left: 4px solid {f['color']};">
          <div class="flex items-center justify-between gap-3">
            <div class="flex items-center gap-3 min-w-0">
              <img src="/static/teams/{_esc(tid)}.png" alt="{_esc(f['name'])} crest" width="48" height="48" class="shrink-0 object-contain" style="width:48px;height:48px;" />
              <div class="min-w-0">
                <h2 class="text-lg font-bold text-white truncate">{_esc(f['name'])} ({_esc(f['short'])})</h2>
                <p class="text-xs text-slate-400">{_esc(f['personality'])} | {f['titles']} Titles</p>
              </div>
            </div>
            <span class="px-2.5 py-1 rounded text-xs font-mono text-white shrink-0" style="background:{f['color']};">{_esc(tid)}</span>
          </div>
          <div class="panel-inner p-3 text-xs space-y-1">
            <div class="font-semibold text-slate-200">Home Ground: {_esc(g['name'])}, {_esc(g['city'])}</div>
            <div class="font-mono text-slate-400">Avg 1st Inn: {g['avg1st']} | Chase Win: {g['chaseWin']}% | Pace {g['pace']} / Spin {g['spin']}</div>
            <p class="text-slate-400">{_esc(g['note'])}</p>
          </div>
          <div class="text-xs text-slate-300 space-y-1">
            <div><strong>Head Coach:</strong> {_esc(wr['head']['name'])}: {_esc(wr['head']['style'])}</div>
            <div><strong>Bowling Coach:</strong> {_esc(wr['bowl']['name'])}: {_esc(wr['bowl']['style'])}</div>
            <div><strong>Chief Scout:</strong> {_esc(wr['scout']['name'])}: {_esc(wr['scout']['style'])}</div>
          </div>
        </article>
        """)

    body = f"""
    <p class="text-sm text-slate-300 mb-6 aa-play-intro">
      Every franchise starts with a Rs 150 Cr Mega Auction purse, Rs 15 Cr Treasury, distinct AI bidding tendencies, and a calibrated home stadium pitch model.
      <a href="/play" class="aa-text-neon hover:underline font-semibold">Pick your franchise in the simulator</a>.
    </p>
    <div class="grid grid-cols-1 md:grid-cols-2 gap-5">
      {"".join(cards)}
    </div>
    """
    return _render_layout(
        path="/teams",
        title=f"Franchises, Stadiums & War Rooms | {SITE_NAME}",
        description="Compare all 6 franchises, home stadium pace/spin ratings, chase win percentages, and coaching War Rooms in Auction Arena 2027.",
        h1="Franchises, Home Stadiums & War Rooms",
        body_html=body,
        breadcrumbs=[("Home", "/"), ("Franchises & Stadiums", "/teams")],
    )


def render_rules_page() -> str:
    body = """
    <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
      <section class="panel p-6 space-y-2">
        <h2 class="text-lg font-bold text-white">1. Mega &amp; Mini Auction Rules</h2>
        <p class="text-sm text-slate-300">
          Draft from 200 players across 6 sets within a Rs 150 Cr Mega Purse (up to 22 squad players, max 8 overseas).
          Hard-cap protection reserves Rs 30 L per remaining mandatory slot up to 15 players.
        </p>
        <p class="text-sm text-slate-400">
          If any team finishes below 11 players, the engine automatically assigns Emergency Loan Cover players so all fixtures can proceed.
        </p>
      </section>
      <section class="panel p-6 space-y-2">
        <h2 class="text-lg font-bold text-white">2. Playing XI &amp; Live T20 Engine</h2>
        <p class="text-sm text-slate-300">
          Select 11 players (maximum 4 overseas) before the Coin Toss. Simulate ball-by-ball, over-by-over, or full matches
          with Batting Tempo (Balanced, Blitz, Lockdown), Bowling Plans (Standard, Wicket Hunt, Yorker Lock), and 1 Impact Sub per match.
        </p>
        <p class="text-sm text-slate-400">
          Tied matches trigger an automatic Super Over, and the top 4 league teams advance to Q1, Eliminator, Q2, and Final.
        </p>
      </section>
      <section class="panel p-6 space-y-2">
        <h2 class="text-lg font-bold text-white">3. Off-Season Hub &amp; Season Evolution</h2>
        <p class="text-sm text-slate-300">
          Collect gate receipts, TV rights, win bonuses, playoff prizes, and Cap awards into your Treasury, then convert Treasury to Purse at a 2:1 ratio.
        </p>
        <p class="text-sm text-slate-400">
          Release 1 to 3 players (100% purse refund) using the AI Release Advisor, negotiate swaps or loans, and advance into a +Rs 25 Cr Mini Auction or Rs 150 Cr Mega Reset.
        </p>
      </section>
      <section class="panel p-6 space-y-2">
        <h2 class="text-lg font-bold text-white">4. Ready to Manage?</h2>
        <p class="text-sm text-slate-300">
          Create a persistent manager account or jump straight in with 1-click Guest access. All saves are stored securely in SQLite on the server.
        </p>
        <div class="pt-2">
          <a href="/play" class="btn-primary px-5 py-2.5 text-sm">Start Playing</a>
        </div>
      </section>
    </div>
    """
    return _render_layout(
        path="/rules",
        title=f"Auction, Match & Off-Season Rules | {SITE_NAME}",
        description="Learn the official Mega Auction caps, Emergency Loan Cover, Playing XI overseas limits, Super Over rules, and Off-Season mechanics.",
        h1="Dynasty Simulator Rules & Mechanics",
        body_html=body,
        breadcrumbs=[("Home", "/"), ("Game Rules", "/rules")],
    )


def render_about_page() -> str:
    local_biz_schema = {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": "Auction Arena Studio",
        "url": SITE_URL,
        "image": f"{SITE_URL}/static/og-image.png",
        "description": "Independent cricket strategy game studio building Auction Arena 2027.",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Indiranagar 100 Feet Road",
            "addressLocality": "Bengaluru",
            "addressRegion": "Karnataka",
            "postalCode": "560038",
            "addressCountry": "IN",
        },
        "openingHours": "Mo-Fr 09:30-18:30",
        "priceRange": "Free",
    }
    body = f"""
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
      <section class="lg:col-span-7 panel p-6 space-y-3">
        <h2 class="text-lg font-bold text-white">Built for Cricket Tacticians</h2>
        <p class="text-sm text-slate-300">
          Auction Arena 2027 is engineered by <strong>Auction Arena Studio</strong> as a server-authoritative T20 franchise simulation.
          Every auction bid, pitch matchup, wagon-wheel shot angle, and off-season contract negotiation runs on a FastAPI and SQLite backend with full state persistence.
        </p>
        <p class="text-sm text-slate-400">
          Explore <a href="/teams" class="aa-text-neon hover:underline font-medium">Franchises &amp; Stadiums</a>, review the <a href="/rules" class="aa-text-neon hover:underline font-medium">Game Rules</a>, or open <a href="/play" class="aa-text-neon hover:underline font-medium">Play Simulator</a>.
        </p>
      </section>
      <aside class="lg:col-span-5 panel p-6 space-y-2 text-sm">
        <h2 class="text-lg font-bold text-white">Studio Details</h2>
        <p class="text-slate-300"><strong>Auction Arena Studio</strong></p>
        <p class="text-slate-400">Indiranagar 100 Feet Road, Bengaluru, Karnataka 560038, India</p>
        <p class="text-slate-400">Support Hours: Monday to Friday, 09:30 to 18:30 IST</p>
        <p class="text-slate-400">Canonical Domain: <a href="/" class="aa-text-neon hover:underline">{_esc(SITE_URL)}</a></p>
      </aside>
    </div>
    """
    return _render_layout(
        path="/about",
        title=f"About & Studio | {SITE_NAME}",
        description="About Auction Arena Studio in Bengaluru, India and the server-authoritative architecture powering Auction Arena 2027.",
        h1="About Auction Arena 2027",
        body_html=body,
        breadcrumbs=[("Home", "/"), ("About & Studio", "/about")],
        schemas=[local_biz_schema],
    )


def render_terms_page() -> str:
    body = f"""
    <div class="panel p-6 space-y-4 text-sm text-slate-300 max-w-4xl">
      <p class="text-xs font-mono text-slate-400">Effective Date: December 10, 2026 | Domain: {_esc(SITE_URL)}</p>
      <section class="space-y-2">
        <h2 class="text-lg font-bold text-white">1. Acceptance of Terms</h2>
        <p>By accessing or playing { _esc(SITE_NAME) }, you agree to use the simulator for personal, non-commercial entertainment and comply with applicable laws.</p>
      </section>
      <section class="space-y-2">
        <h2 class="text-lg font-bold text-white">2. Accounts &amp; Fair Play</h2>
        <p>You are responsible for keeping your manager credentials secure. Automated abuse, rate-limit bypassing, or attempts to access another user's dynasty data are prohibited.</p>
      </section>
      <section class="space-y-2">
        <h2 class="text-lg font-bold text-white">3. Virtual Currency &amp; Data</h2>
        <p>All auction purses, treasury balances, player contracts, and trophies are virtual game states with no real-world monetary value. Saved dynasties may be deleted by the account owner at any time.</p>
      </section>
      <section class="space-y-2">
        <h2 class="text-lg font-bold text-white">4. Disclaimer</h2>
        <p>The software is provided on an as-is basis without warranty. For questions, review our <a href="/privacy" class="aa-text-neon hover:underline font-medium">Privacy Policy</a> or <a href="/about" class="aa-text-neon hover:underline font-medium">About &amp; Studio</a> page.</p>
      </section>
    </div>
    """
    return _render_layout(
        path="/terms",
        title=f"Terms of Service | {SITE_NAME}",
        description="Terms of Service governing account usage, fair play, and virtual game data on Auction Arena 2027.",
        h1="Terms of Service",
        body_html=body,
        breadcrumbs=[("Home", "/"), ("Terms of Service", "/terms")],
    )


def render_privacy_page() -> str:
    body = f"""
    <div class="panel p-6 space-y-4 text-sm text-slate-300 max-w-4xl">
      <p class="text-xs font-mono text-slate-400">Effective Date: December 10, 2026 | Operator: Auction Arena Studio</p>
      <section class="space-y-2">
        <h2 class="text-lg font-bold text-white">1. Data We Collect</h2>
        <p>When you register an account, we store your chosen username, email address, and a salted PBKDF2-HMAC-SHA256 password hash. Guest sessions generate a temporary manager identifier.</p>
      </section>
      <section class="space-y-2">
        <h2 class="text-lg font-bold text-white">2. How Data Is Used</h2>
        <p>Your data is used strictly to authenticate your session (via HMAC-SHA256 bearer tokens stored in browser localStorage) and persist your saved dynasties, match scorecards, and Hall of Fame records.</p>
      </section>
      <section class="space-y-2">
        <h2 class="text-lg font-bold text-white">3. Data Retention &amp; Deletion</h2>
        <p>You can delete any saved dynasty directly from the Dynasty Hub, which cascades and removes all associated squads, matches, and Hall of Fame records from the SQLite database.</p>
      </section>
      <section class="space-y-2">
        <h2 class="text-lg font-bold text-white">4. Third-Party Tracking</h2>
        <p>This application uses no third-party advertising trackers or external analytics scripts. See our <a href="/terms" class="aa-text-neon hover:underline font-medium">Terms of Service</a> for usage rules.</p>
      </section>
    </div>
    """
    return _render_layout(
        path="/privacy",
        title=f"Privacy Policy | {SITE_NAME}",
        description="Privacy Policy explaining how Auction Arena 2027 handles manager accounts, authentication tokens, and saved dynasty data.",
        h1="Privacy Policy",
        body_html=body,
        breadcrumbs=[("Home", "/"), ("Privacy Policy", "/privacy")],
    )


def render_404_page(requested_path: str) -> str:
    body = f"""
    <div class="panel p-8 max-w-xl mx-auto text-center space-y-4">
      <div class="text-3xl font-extrabold font-mono text-amber-400">404</div>
      <p class="text-sm text-slate-300">
        The page <code class="font-mono text-white">{_esc(requested_path)}</code> was hit for six out of the stadium and does not exist.
      </p>
      <div class="flex flex-wrap justify-center gap-3 pt-2">
        <a href="/" class="btn-primary px-5 py-2.5 text-sm">Back to Home</a>
        <a href="/play" class="btn-secondary px-5 py-2.5 text-sm">Launch Simulator</a>
        <a href="/teams" class="btn-secondary px-5 py-2.5 text-sm">View Franchises</a>
      </div>
    </div>
    """
    return _render_layout(
        path="/404",
        title=f"404 Page Not Found | {SITE_NAME}",
        description="The requested page could not be found on Auction Arena 2027.",
        h1="Page Not Found (404)",
        body_html=body,
        breadcrumbs=[("Home", "/"), ("404 Not Found", "/404")],
        noindex=True,
    )
