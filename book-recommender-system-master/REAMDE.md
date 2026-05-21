# Book Recommender — Professional Overview

A lightweight Flask application that provides two core experiences:

- A landing page showing the Top 50 books (with cover, author, votes, and rating).
- A recommendation UI that returns similar book suggestions for a supplied book title.

This repository contains a minimal, production-ready structure and guidance for running locally or deploying to a WSGI host.

## Features

- Fast, offline recommendations using precomputed similarity matrices and pickled data frames.
- Friendly, accessible UI with SEO metadata and Open Graph tags.
- Fuzzy title matching and informative user messages for better UX.

## Contents

- `app.py` — Flask application and routes.
- `templates/` — Jinja2 HTML templates (`index.html`, `recommend.html`).
- `popular.pkl`, `pt.pkl`, `books.pkl`, `similarity_scores.pkl` — model/data artifacts (expected to be present in repo root).
- `requirements.txt` — Python dependencies.

> Note: The pickled data files are required for the app to function. If they are missing, the app will fail to load.

## Installation

1. Create and activate a Python virtual environment (recommended):

```bash
python -m venv .venv
source .venv/Scripts/activate    # Windows PowerShell
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Ensure the required pickle files are in the repository root: `popular.pkl`, `pt.pkl`, `books.pkl`, `similarity_scores.pkl`.

## Running locally

Start the app in development mode:

```bash
set FLASK_DEBUG=1        # Windows PowerShell
python app.py
```

By default the app runs on `http://127.0.0.1:5000`. You can override host and port with environment variables `FLASK_RUN_HOST` and `FLASK_RUN_PORT`.

## Production / Deployment

This app is WSGI-compatible and can be served using `gunicorn` or any WSGI host. Example using `gunicorn`:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

If deploying to a PaaS (Heroku, Render, etc.) provide the pickle files via build artifacts, an attached storage volume, or an object store and update the app to load from that location.

## Configuration

- `FLASK_RUN_HOST` — host to bind when running `app.py` directly (default `127.0.0.1`).
- `FLASK_RUN_PORT` — port number (default `5000`).
- `FLASK_DEBUG` — enable debug mode.

## UX and SEO Notes

- Templates include viewport, canonical URL, Open Graph and Twitter metadata, and JSON-LD site schema to improve search result presentation and social previews.
- Images use `alt` attributes and lazy-loading for accessibility and performance.

## Troubleshooting

- Missing pickles: confirm the pickled files exist and are readable. Use `pickle.load(open('file.pkl','rb'))` to test loading.
- Encoding/index errors: the recommendation route uses exact lookup then fuzzy matching; pass full/near-full titles for best results.

## Contributing

Contributions are welcome. Open an issue to discuss changes and submit pull requests. Keep changes focused and include tests where appropriate.

## License

This project does not include an explicit license file. Add `LICENSE` or consult the project owner for licensing.
