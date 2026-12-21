import unittest
from html.parser import HTMLParser
from xml.etree import ElementTree

from build import render
from stats import summarize


class Images(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cards = set()
        self.widths = []
        self.alt = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("img", "source"):
            self.cards.add((attrs.get("src") or attrs["srcset"]).split("/")[-1].split("?")[0])
        if tag == "img":
            self.widths.append(float(attrs["width"].rstrip("%")))
            self.alt.append(attrs["alt"])


def sample():
    return {
        "today": "2026-01-03",
        "days": {"2025-12-31": 3, "2026-01-01": 4, "2026-01-03": 1},
        "repos": [
            {"name": name, "stargazerCount": 1, "primaryLanguage": {"name": lang} if lang else None}
            for name, lang in [("test", "Rust"), ("app", "Rust"), ("backend", "Go"), ("docs", None)]
        ],
    }


class TestProfile(unittest.TestCase):
    def test_calendar(self):
        stats = summarize(sample())
        self.assertEqual(stats["total"], 8)
        self.assertEqual(stats["active"], 3)
        self.assertEqual(stats["best"], 2)
        self.assertEqual(stats["months"], [5])
        self.assertEqual(stats["grid"][-4:], [3, 4, 0, 1])
        self.assertEqual(stats["languages"], {"Rust": 2, "Go": 1})
        self.assertEqual(stats["repo_count"], 4)

    def test_readme(self):
        readme, files = render(summarize(sample()))
        parser = Images()
        parser.feed(readme)
        self.assertEqual(parser.cards, files.keys())
        self.assertTrue(all(parser.alt))
        self.assertEqual(len(parser.widths), 13)
        self.assertNotIn("Featured projects", readme)
        self.assertNotIn("Smart Campus Assistant", readme)
        self.assertNotIn("@keyframes", "".join(files.values()))
        width = 0
        for n in parser.widths:
            width += n
            self.assertLessEqual(width, 100)
            if width >= 99.98:
                width = 0
        self.assertEqual(width, 0)
        for name, svg in files.items():
            with self.subTest(file=name):
                root = ElementTree.fromstring(svg)
                self.assertTrue(root.find("{*}title").text)
                self.assertLess(len(svg.encode()), 150_000)
                self.assertNotRegex(svg, r"<(script|image|foreignObject)|\bhref=")

    def test_empty_year(self):
        data = sample()
        data["days"] = {}
        stats = summarize(data)
        self.assertEqual(stats["best"], 0)
        render(stats)
