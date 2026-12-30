import unittest
from unittest.mock import Mock, patch

import extract_sitemap


class SitemapFilterTest(unittest.TestCase):
    def test_keeps_only_pages_from_the_sitemap_domain(self):
        xml = (
            "<urlset><url><loc>https://example.com/tag/btc</loc></url>"
            "<url><loc>https://example.com/post</loc></url>"
            "<url><loc>https://example.com/</loc></url>"
            "<url><loc>https://other.com/post</loc></url></urlset>"
        )
        with patch("extract_sitemap.requests.get", return_value=Mock(content=xml.encode())):
            urls = extract_sitemap.extract_article_urls(["https://example.com/tag-sitemap.xml"])
        self.assertEqual(urls, ["https://example.com/tag/btc", "https://example.com/post"])

    def test_extracts_tags_from_any_domain(self):
        urls = ["https://example.com/tag/btc", "https://example.com/post"]
        self.assertEqual(extract_sitemap.extract_tags(urls), [["btc"], []])


if __name__ == "__main__":
    unittest.main()
