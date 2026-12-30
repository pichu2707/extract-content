import pandas as pd

from extract_sitemap import (
    extract_article_urls,
    extract_head,
    extract_sitemap_urls,
    extract_tags,
)

sitemap_url = "https://www.tudominio.com/sitemap.xml"


def tags_to_csv(
    tags: list[list[str]], heads: list[str], filename: str = "tags.csv"
) -> pd.DataFrame:
    """
    Guardar la etiqueta y el título de cada artículo en un archivo CSV.
    """
    df = pd.DataFrame({"tag": [", ".join(t) for t in tags], "head": heads})
    df.to_csv(filename, index=False)
    print(f"CSV creado: {filename}")
    return df


def main() -> None:
    article_urls = extract_article_urls(extract_sitemap_urls(sitemap_url))
    tags_to_csv(extract_tags(article_urls), extract_head(article_urls))


if __name__ == "__main__":
    main()
