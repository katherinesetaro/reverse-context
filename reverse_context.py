"""Reverse-engineering helper: send a URL, get the context Claude needs to write the build prompt / teardown.
Usage: python reverse_context.py <github url | owner/repo | website url>
GitHub repo -> metadata, languages, root tree, README, package manifests (public GitHub API, no key; set GITHUB_TOKEN to raise limits).
Website     -> title, meta, headings, nav/links, scripts/stylesheets, detected stack hints.
Claude then writes the synthetic prompt / teardown from this output (no LLM key needed)."""
import sys, re, json, os, html, urllib.request, urllib.parse

def get(url, accept=None, limit=2_000_000):
    h = {"User-Agent": "Mozilla/5.0 reverse-context"}
    if accept: h["Accept"] = accept
    tok = os.environ.get("GITHUB_TOKEN")
    if tok and "api.github.com" in url: h["Authorization"] = "Bearer " + tok
    return urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=40).read(limit).decode("utf-8", "ignore")

def repo_context(owner, repo):
    api = f"https://api.github.com/repos/{owner}/{repo}"
    m = json.loads(get(api, "application/vnd.github+json"))
    print(f"# REPO {m['full_name']}\ndescription: {m.get('description')}\nhomepage: {m.get('homepage')}\nlanguage: {m.get('language')}  stars: {m.get('stargazers_count')}  license: {(m.get('license') or {}).get('spdx_id')}\ntopics: {', '.join(m.get('topics', []))}\ndefault branch: {m.get('default_branch')}  updated: {m.get('pushed_at')}")
    try: print("languages:", json.loads(get(api + "/languages")))
    except Exception: pass
    items = json.loads(get(api + "/contents"))
    print("\n## ROOT TREE")
    for it in items: print(("[dir] " if it["type"] == "dir" else "      ") + it["name"])
    for name in ("README.md", "readme.md", "README"):
        try:
            raw = get(f"https://raw.githubusercontent.com/{owner}/{repo}/{m.get('default_branch','main')}/{name}")
            print(f"\n## {name} (first 6000 chars)\n{raw[:6000]}"); break
        except Exception: continue
    for f in ("package.json", "pyproject.toml", "requirements.txt", "Cargo.toml", "go.mod"):
        if any(it["name"] == f for it in items):
            try: print(f"\n## {f}\n{get(f'https://raw.githubusercontent.com/{owner}/{repo}/{m.get('default_branch','main')}/{f}')[:3000]}")
            except Exception: pass
    for d in ("app", "src", "lib", "components", "pages"):
        if any(it["name"] == d and it["type"] == "dir" for it in items):
            try:
                sub = json.loads(get(api + f"/contents/{d}"))
                print(f"\n## /{d} (one level): " + ", ".join(s["name"] for s in sub[:40]))
            except Exception: pass

def site_context(url):
    t = get(url)
    g = lambda p: (html.unescape(re.sub(r"\s+", " ", re.search(p, t, re.I | re.S).group(1))).strip() if re.search(p, t, re.I | re.S) else None)
    title = g(r"<title[^>]*>(.*?)</title>")
    desc = g(r"""<meta[^>]+name=["']description["'][^>]+content=["'](.*?)["']""")
    print(f"# SITE {url}\ntitle: {title}\ndescription: {desc}")
    for tag in ("h1", "h2", "h3"):
        hs = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h))).strip() for h in re.findall(rf"<{tag}[^>]*>(.*?)</{tag}>", t, re.I | re.S)]
        print(f"{tag.upper()}: {[h for h in hs if h][:12]}")
    hints = [k for k, p in {"Next.js": "_next/", "React": "react", "Vue": "vue", "Shopify": "cdn.shopify.com", "Squarespace": "squarespace", "WordPress": "wp-content", "Webflow": "webflow", "Vercel": "vercel", "Tailwind": "tailwind", "Stripe": "stripe.com", "Google Analytics": "googletagmanager|google-analytics"}.items() if re.search(p, t, re.I)]
    print("stack hints:", hints)
    links = sorted(set(urllib.parse.urljoin(url, l) for l in re.findall(r'href=["\']([^"\'#]+)["\']', t)))
    print("links:", [l for l in links if not re.search(r"\.(css|js|png|jpg|svg|ico|woff2?)(\?|$)", l)][:25])

arg = sys.argv[1].strip()
m = re.match(r"^(?:https?://github\.com/)?([\w.-]+)/([\w.-]+?)(?:\.git|/.*)?$", arg)
if m and ("github.com" in arg or not arg.startswith("http")): repo_context(m.group(1), m.group(2))
else: site_context(arg if arg.startswith("http") else "https://" + arg)
