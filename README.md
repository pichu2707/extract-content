# Extract Content

A small Python script that reads a sitemap, collects page URLs from its tag sitemaps and exports their tags and titles to CSV.

## Requirements

- Python 3.12+

## Installation

```bash
git clone https://github.com/pichu2707/extract-content.git
cd extract-content
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

1. Set `sitemap_url` in `main.py` (it ships with a placeholder domain).
2. Run:

```bash
python main.py
```

The output is `tags.csv`, with one row per page and the columns `tag` (empty unless the URL contains `/tag/`) and `head` (the title).

Run the tests, which need no network access, with:

```bash
python -m unittest discover -s tests -t .
```

## How it works

| Step | Behavior |
|------|----------|
| Sitemap | Keeps the `<loc>` entries whose URL contains `tag` |
| Articles | Reads each of those and keeps URLs from the same domain as the sitemap |
| Tags | Takes the slug from URLs containing `/tag/` |
| Titles | Reads `h1.entry-title`, or `No title found` |
| Export | Writes `tags.csv` with pandas |

## Structure

| File | Content |
|------|---------|
| `main.py` | Entry point and CSV export |
| `extract_sitemap.py` | Sitemap parsing, tag and title extraction |
| `tests/` | Offline unit tests |
| `pyproject.toml`, `requirements.txt` | Dependencies |

## Limitations

- Titles are only read from `h1.entry-title`, a class common in WordPress themes; other pages return `No title found`.
- Only sitemap entries whose URL contains `tag` are followed.
- No command-line arguments, concurrency, timeouts, retries or JavaScript rendering.

## License

MIT, as stated by the author. The repository does not include a license file.

## Author

Javi Lázaro, <https://javilazaro.es>
