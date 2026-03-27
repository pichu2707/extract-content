
# 🚀 Extract Content

<p align="center">
  <b>Extract structured content from any website using its sitemap</b><br>
  URLs · Slugs · Titles → CSV ready for SEO & data analysis
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.12%2B-blue">
  <img src="https://img.shields.io/badge/status-active-success">
  <img src="https://img.shields.io/badge/license-MIT-green">
  <img src="https://img.shields.io/badge/use%20case-SEO%20%7C%20Scraping%20%7C%20Data-orange">
</p>

---

## ✨ What is this?

**Extract Content** is a lightweight Python tool that:

* Reads a sitemap XML
* Crawls all URLs
* Extracts key on-page data
* Outputs everything into a structured CSV

Built for **SEO professionals, data analysts and developers** who need clean, structured website data fast.

---

## ⚡ Features

* 🗺️ Parse sitemap XML automatically
* 🔗 Extract all URLs from a website
* 📰 Scrape page `<title>`
* 🧩 Generate clean slugs from URLs
* 📄 Export structured dataset to CSV (via pandas)
* ⚙️ Minimal dependencies, maximum performance

---

## 🎯 Use Cases

* SEO audits (content inventory)
* Website structure analysis
* Content gap analysis
* Dataset generation for NLP / AI
* Monitoring site changes over time
* Internal linking analysis (base dataset)

---

## 🧠 How it works

```text
Sitemap → URLs → Crawl pages → Extract title → Generate slug → Export CSV
```

---

## 🏗️ Project Structure

```bash
extract-content/
├── extract_sitemap.py   # Sitemap parsing & URL extraction
├── main.py              # Entry point
├── requirements.txt     # Dependencies
├── pyproject.toml       # Project config
└── README.md
```

---

## 🧰 Tech Stack

* Python 3.12+
* BeautifulSoup4
* pandas

---

## 🚀 Installation

```bash
git clone https://github.com/pichu2707/extract-content.git
cd extract-content
```

### Create virtual environment

```bash
python -m venv venv
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

Basic execution:

```bash
python main.py
```

> ⚠️ Configure your sitemap URL inside the script.

---

## 📊 Output Example

```csv
url,slug,title
https://example.com/blog/seo-guide,seo-guide,SEO Guide for Beginners
https://example.com/contact,contact,Contact Us
```

---

## 🔧 Example Workflow (SEO)

1. Extract all URLs from sitemap
2. Generate CSV dataset
3. Import into Google Sheets / BigQuery
4. Enrich with:

   * Search Console data
   * Crawl data (Screaming Frog)
5. Analyze content performance & gaps

---

## ⚠️ Limitations

* No concurrency (yet)
* Basic HTML parsing (no JS rendering)
* Relies on sitemap quality
* Some pages may not return `<title>`

---

## 🛣️ Roadmap

* [ ] CLI arguments (`--sitemap`, `--output`)
* [ ] Async crawling (faster extraction)
* [ ] Meta description extraction
* [ ] H1 extraction
* [ ] JS rendering (Playwright)
* [ ] API mode (FastAPI)

---

## 🤝 Contributing

PRs are welcome.

```bash
git checkout -b feature/your-feature
```

---

## 📄 License

MIT

---

## 👤 Author

**Javi Lázaro**
🌐 https://javilazaro.es

---

## ⭐️ Support

If this project helps you:

👉 Star the repo
👉 Share it with your team
👉 Use it in your SEO workflows

---

## 💡 Pro Tip

Combine this tool with:

* Google Search Console API
* Screaming Frog exports
* Log analysis

→ Build a **complete SEO data pipeline**

