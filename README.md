# reverse-context

Turns any GitHub repo or website into a compact, agent-ready context block. I use it daily: when I pull a new open-source tool into my stack, or study a competitor's site, the agent already in the session reads this output and writes the teardown, the integration plan or the build prompt. No second model, no extra API bill.

```bash
python reverse_context.py owner/repo
python reverse_context.py https://github.com/owner/repo
python reverse_context.py https://example.com
```

**GitHub repo:** description, homepage, main language, stars, license, topics, default branch, last update, language breakdown, root file tree, the first 6,000 characters of the README, package manifests (`package.json`, `pyproject.toml`, `requirements.txt`, `Cargo.toml`, `go.mod`) and one level of `app/`, `src/`, `lib/`, `components/`, `pages/`.

**Website:** title, meta description, H1-H3 headings, stack hints (Next.js, React, Vue, Shopify, Squarespace, WordPress, Webflow, Vercel, Tailwind, Stripe, Google Analytics) and up to 25 page links.

The coding agent (Claude Code in my setup) reads the output and writes the teardown or the build prompt itself, so there is no second model bill.

## Why

[GitReverse](https://github.com/filiksyos/gitreverse) (MIT) does this as a web app, but its "reverse" step needs a paid LLM key. When the agent already in the session is the model, the only missing piece is clean context, which is what this script produces.

## Requirements

Python 3.12+ (standard library only). Uses the public GitHub API; set `GITHUB_TOKEN` to raise the rate limit.

**Status:** in daily use since October 2026.

## License

MIT. See [LICENSE](LICENSE).
