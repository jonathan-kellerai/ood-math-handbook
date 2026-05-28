# Build & verification — for agents

How to build, run, and verify this repository. Run these before every commit.

## Prerequisites

- **Node.js 22** — CI pins `NODE_VERSION: "22"`.
- **Python 3.11** for the docs-generator step — CI pins `PYTHON_VERSION: "3.11"`.
- Python packages `jinja2` and `pyyaml` must be importable; `watchdog` is
  optional and only needed for the generator's `--watch` mode. See the caveat
  below.

## npm scripts

From `package.json`:

| Script | Command | Purpose |
| --- | --- | --- |
| `npm run dev` | `vite` | Vite dev server with hot reload for the React app |
| `npm run build` | `python docs-generator/build.py && vite build` | Full build: render docs HTML, then bundle the SPA |
| `npm run build:docs` | `python docs-generator/build.py` | Docs-generator step only |
| `npm run build:vite` | `vite build` | SPA bundle only |
| `npm run preview` | `vite preview` | Serve the built `dist/` locally |

## The docs-generator chain

`docs-generator/build.py` is a Python + Jinja2 static-site renderer. It loads
the YAML files in `docs-generator/data/`, renders the Jinja2 templates in
`docs-generator/templates/`, and writes static HTML. `npm run build` runs it
before `vite build`.

## Vercel deployment

`vercel.json` sets the framework to `vite`, the build command to
`npm run build:vite` (Vercel does not re-run the Python step — the committed,
pre-generated HTML is used), and the output directory to `dist/`. It also sets
hardened response headers: a `Content-Security-Policy` whose `connect-src`
allows only `'self'` and `https://api.anthropic.com`, plus `X-Frame-Options:
DENY`, `X-Content-Type-Options: nosniff`, and a restrictive `Permissions-Policy`.
All routes rewrite to `/index.html` for SPA routing.

## Verify before every commit

1. `npm run build` — must exit 0. This is the same check CI's `quality-js` job
   runs.
2. Let lefthook run its full pre-commit pipeline; do not bypass it with
   `--no-verify`.
3. For Markdown-only changes, `npx markdownlint-cli2 "**/*.md" "#node_modules"`
   mirrors CI's `quality-docs` job.

## Caveat: Python dependencies are not yet declared

There is currently no `requirements.txt` or `pyproject.toml`. `npm run build`
assumes `jinja2` and `pyyaml` are already importable in the environment. On a
fresh clone the Python step fails with `ModuleNotFoundError` until those
packages are installed. Until a manifest lands, install them explicitly:

```bash
pip install jinja2 pyyaml
```
