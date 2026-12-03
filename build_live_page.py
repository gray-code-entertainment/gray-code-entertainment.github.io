#!/usr/bin/env python3
"""Add a Live Streams tab to graycodeenterprise.net.
Kris, Dec 3, 2026 voice call: add a section/tab for live streams so people
can go on the website and watch the stream. He goes live on different
platforms, but only ONE stream feed on the page.
Design: one main player — Twitch @graycodeent (the only feed with a reliable
inline website embed) — plus Watch On cards linking out to every platform
he goes live on, and tonight's featured live (Chris Tyson, 7PM EST).
"""
import re, shutil, os

ROOT = "/home/hatch/workspace/gce-site-clone"
FLYER_SRC = "/home/hatch/workspace/your_files/gray-code-live-tonight-flyer-v3.jpg"

# 1. flyer asset
shutil.copy(FLYER_SRC, os.path.join(ROOT, "assets/live-tonight-chris-tyson.jpg"))
print("copied flyer to assets/live-tonight-chris-tyson.jpg")

# 2. build live.html from index.html
with open(os.path.join(ROOT, "index.html")) as f:
    tpl = f.read()

live_main = '''<main id="top">
  <section><div class="wrap">
    <div class="label">Live</div>
    <h2>Live Streams</h2>
    <p class="lead">Watch Gray Code Entertainment live, right here on the site. One stream, one player — when we're live, it's playing below. When we're live on a different platform, tap that platform under the player.</p>

    <div class="feature" style="margin-top:28px">
      <img src="assets/live-tonight-chris-tyson.jpg" alt="Going Live Tonight with Chris Tyson — Music Funding Academy, Thursday Dec 3, 7PM EST, Artists Tap In, Free Game" />
      <div class="feature-txt">
        <span class="coming-tag">Tonight — 7PM EST</span>
        <h3>Going Live Tonight<br>with Chris Tyson</h3>
        <p>Music Funding Academy. Artists tap in — free game, Thursday Dec 3 at 7PM EST.</p>
        <div class="artist-actions">
          <a class="btn btn-gold" href="#watch">Watch the Stream ↓</a>
          <a class="btn btn-outline" href="https://www.instagram.com/gray_code_enterprise/" target="_blank" rel="noopener">Follow on Instagram</a>
        </div>
      </div>
    </div>

    <div id="watch" class="player" style="margin-top:28px">
      <div class="player-head"><b>Now Streaming — Twitch @graycodeent</b><span style="color:var(--muted);font-size:13px">If the player is dark, we're not live right now — follow the platforms below so you don't miss the next one.</span></div>
      <div style="position:relative;width:100%;aspect-ratio:16/9;background:#000">
        <iframe src="https://player.twitch.tv/?channel=graycodeent&amp;parent=graycodeenterprise.net&amp;parent=www.graycodeenterprise.net&amp;muted=true" style="position:absolute;inset:0;width:100%;height:100%;border:0" allowfullscreen title="Gray Code Entertainment live stream on Twitch"></iframe>
      </div>
    </div>

    <div style="margin-top:36px">
      <div class="label">Also Live On</div>
      <h2 style="font-size:clamp(24px,4vw,36px)">Watch On Your Platform</h2>
      <div class="svc">
        <a class="svc-card" href="https://www.twitch.tv/graycodeent" target="_blank" rel="noopener" style="text-decoration:none;color:inherit"><div class="icon">📺</div><h3>Twitch</h3><p>@graycodeent — the stream playing above, live on Twitch.</p></a>
        <a class="svc-card" href="https://www.youtube.com/@GrayCodeTV/live" target="_blank" rel="noopener" style="text-decoration:none;color:inherit"><div class="icon">▶️</div><h3>YouTube</h3><p>@GrayCodeTV — watch live on YouTube.</p></a>
        <a class="svc-card" href="https://www.tiktok.com/@graycodeent/live" target="_blank" rel="noopener" style="text-decoration:none;color:inherit"><div class="icon">🎵</div><h3>TikTok</h3><p>@graycodeent — watch live on TikTok.</p></a>
        <a class="svc-card" href="https://kick.com/slay038" target="_blank" rel="noopener" style="text-decoration:none;color:inherit"><div class="icon">⚡</div><h3>Kick</h3><p>kick.com/slay038 — watch live on Kick.</p></a>
        <a class="svc-card" href="https://www.instagram.com/gray_code_enterprise/" target="_blank" rel="noopener" style="text-decoration:none;color:inherit"><div class="icon">📸</div><h3>Instagram</h3><p>@gray_code_enterprise — watch live on Instagram.</p></a>
      </div>
    </div>
  </div></section>
</main>'''

live = tpl
live = live.replace(
    '<title>Gray Code Entertainment — Boston Artist Management, Music & Events</title>',
    '<title>Live Streams — Gray Code Entertainment</title>')
live = live.replace(
    'content="Gray Code Entertainment is a Boston artist management, entertainment, media, and events company. Home to HoodBoss and Cam Webbe — music, merch, bookings, and shows."',
    'content="Watch Gray Code Entertainment live — one stream, right here on graycodeenterprise.net. Tonight: Going Live with Chris Tyson, Music Funding Academy, Thu Dec 3, 7PM EST."', 1)
live = live.replace('<link rel="canonical" href="https://graycodeenterprise.net/" />',
                    '<link rel="canonical" href="https://graycodeenterprise.net/live" />')
live = live.replace('<meta property="og:url" content="https://graycodeenterprise.net/" />',
                    '<meta property="og:url" content="https://graycodeenterprise.net/live" />')
live = live.replace('<meta property="og:title" content="Gray Code Entertainment — Boston Artist Management, Music & Events" />',
                    '<meta property="og:title" content="Live Streams — Gray Code Entertainment" />')
live = live.replace('<meta property="og:image" content="https://graycodeenterprise.net/assets/gce-company-logo.jpg" />',
                    '<meta property="og:image" content="https://graycodeenterprise.net/assets/live-tonight-chris-tyson.jpg" />')
live = live.replace('<meta property="og:image:width" content="1170" />',
                    '<meta property="og:image:width" content="1080" />')
live = live.replace('<meta property="og:image:height" content="1094" />',
                    '<meta property="og:image:height" content="1350" />')
live = re.sub(r'<main id="top">.*?</main>', live_main, live, count=1, flags=re.S)
assert 'live-tonight-chris-tyson.jpg' in live and 'player.twitch.tv' in live

with open(os.path.join(ROOT, "live.html"), "w") as f:
    f.write(live)
print("wrote live.html")

# 3. add Live to the nav (desktop + mobile) on every page that has the nav
pages = []
for dirpath, _, files in os.walk(ROOT):
    if ".git" in dirpath:
        continue
    for fn in files:
        if fn.endswith(".html"):
            pages.append(os.path.join(dirpath, fn))
changed = []
for p in pages:
    with open(p) as f:
        s = f.read()
    if 'href="/live"' in s or 'href="/music">Music</a>' not in s:
        continue
    s2 = s.replace('<a href="/music">Music</a>',
                   '<a href="/music">Music</a><a href="/live">Live</a>')
    with open(p, "w") as f:
        f.write(s2)
    changed.append(os.path.relpath(p, ROOT))
print("nav updated in:", changed)

# 4. Start Here card on the home page
with open(os.path.join(ROOT, "index.html")) as f:
    s = f.read()
card = '''      <a class="svc-card" href="/live" style="text-decoration:none;color:inherit"><div class="icon">📺</div><h3>Live Streams</h3><p>Watch GCE live — one stream, right here on the site.</p></a>
'''
if 'href="/live" style="text-decoration:none' not in s:
    s = s.replace('''      <a class="svc-card" href="/artists"''', card + '''      <a class="svc-card" href="/artists"''', 1)
    with open(os.path.join(ROOT, "index.html"), "w") as f:
        f.write(s)
    print("added Live card to home page")

# 5. sitemap
with open(os.path.join(ROOT, "sitemap.xml")) as f:
    sm = f.read()
if "/live<" not in sm:
    sm = sm.replace('  <url><loc>https://graycodeenterprise.net/music</loc>',
                    '  <url><loc>https://graycodeenterprise.net/live</loc><lastmod>2026-12-03</lastmod><changefreq>weekly</changefreq></url>\n  <url><loc>https://graycodeenterprise.net/music</loc>', 1)
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write(sm)
    print("sitemap updated")
print("done")
