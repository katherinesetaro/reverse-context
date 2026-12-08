# reverse-context

A context engineering tool that converts any GitHub repository or public website into compact, structured context for AI analysis.

**Business application:** technology evaluation, market research and integration planning. The active AI agent works directly from the output, so no additional model or API key is required.

```bash
python reverse_context.py owner/repo
python reverse_context.py https://github.com/owner/repo
python reverse_context.py https://example.com
```

**GitHub repo:** description, homepage, main language, stars, license, topics, default branch, last update, language breakdown, root file tree, the first 6,000 characters of the README, package manifests (`package.json`, `pyproject.toml`, `requirements.txt`, `Cargo.toml`, `go.mod`) and one level of `app/`, `src/`, `lib/`, `components/`, `pages/`.

**Website:** title, meta description, H1-H3 headings, stack hints (Next.js, React, Vue, Shopify, Squarespace, WordPress, Webflow, Vercel, Tailwind, Stripe, Google Analytics) and up to 25 page links.

The output is plain text and works with any AI environment, including Claude Code, Codex and Gemini.

## Design rationale

[GitReverse](https://github.com/filiksyos/gitreverse) (MIT) provides a comparable web application that relies on a separate LLM key. This tool supplies the context alone and leaves analysis to the agent already in use.

## Requirements

Python 3.12+ (standard library only). Uses the public GitHub API; set `GITHUB_TOKEN` to raise the rate limit.

**Status:** in use since October 2026.

## License

MIT. See [LICENSE](LICENSE).
