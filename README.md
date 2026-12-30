# Extract Content

A small Python script that reads a sitemap, collects article URLs from its tag sitemaps and is meant to export their tags and titles to CSV. It is a prototype: see [Limitations](#limitations) before using it.

## Requirements

- Python 3.12+

## Installation

```bash
git clone https://github.com/pichu2707/extract-content.git
cd extract-content
python -m venv venv
source venv/bin/activate
pip install beautifulsoup4 lxml pandas requests
```

Do not use `requirements.txt`: it is a dump of operating system packages and does not list the libraries this project needs.

## Usage

1. Set `sitemap_url` in `main.py` (it ships with a placeholder domain).
2. Run:

```bash
python main.py
```

The intended output is `tags.csv` with the columns `tag` and `head`.

## How it works

| Step | Behavior |
|------|----------|
| Sitemap | Keeps the `<loc>` entries whose URL contains `tag` |
| Articles | Reads each of those and keeps URLs starting with `https://news.bitcoin.com/` |
| Tags | Takes the slug from URLs containing `/tag/` |
| Titles | Reads `h1.entry-title`, or `No title found` |
| Export | Writes `tags.csv` with pandas |

## Structure

| File | Content |
|------|---------|
| `main.py` | Entry point and CSV export |
| `extract_sitemap.py` | Sitemap parsing, tag and title extraction |
| `pyproject.toml` | Project metadata |

## Limitations

- The article filter is hardcoded to `news.bitcoin.com`, so other domains yield no rows.
- The CSV export does not work yet: `main.py` calls `tags_to_csv(tags)` without the required `heads` argument, so it ends with a `TypeError`. The function also splits each title into single characters, which would misalign the columns.
- `pyproject.toml` does not declare `requests` or `lxml`.
- No command-line arguments, concurrency, timeouts, retries or JavaScript rendering.

## License

MIT, as stated by the author. The repository does not include a license file.

## Author

Javi Lázaro, <https://javilazaro.es>
