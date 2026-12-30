import re
import unittest
from pathlib import Path
from urllib.parse import urljoin, urlsplit

import yaml


SOURCE = Path(__file__).resolve().parents[1] / "source"
CATALOG = SOURCE / "optimized-deployments"


class OptimizedDeploymentLinksTests(unittest.TestCase):
    def test_sidebar_and_catalog_share_model_urls(self):
        toc = yaml.safe_load((SOURCE / "_toctree.yml").read_text())
        sections = next(s["sections"] for s in toc if s["title"] == "Optimized Deployments")
        self.assertEqual(sections[1]["title"], "Model catalog")
        for item in sections[:4]:
            expected = item["title"].lower().replace(" ", "-")
            self.assertEqual(item["local"], f"optimized-deployments/{expected}")

        overview = (CATALOG / "overview.md").read_text()
        catalog = (CATALOG / "model-catalog.md").read_text()
        cards = re.findall(r'href="\./(models/[^"]+)"', catalog)
        models = {p.relative_to(CATALOG).with_suffix("").as_posix() for p in (CATALOG / "models").glob("*.md")}
        self.assertEqual(set(cards), models)
        trending_cards = re.findall(r'href="\./(models/[^"]+)"', overview)
        trending = next(s["sections"] for s in sections if s["title"] == "Trending Models")
        self.assertEqual(
            [s["local"] for s in trending],
            [f"optimized-deployments/{p}" for p in trending_cards],
        )

    def test_legacy_urls_redirect_to_the_same_pages(self):
        redirects = yaml.safe_load((SOURCE / "_redirects.yml").read_text())
        expected = {"index": "overview", "methodology": "benchmark-methodology", "deploy-a-recipe": "deploy-a-model"}
        expected.update({p.stem: f"models/{p.stem}" for p in (CATALOG / "models").glob("*.md")})
        for old, new in expected.items():
            self.assertEqual(redirects[f"recipes/{old}"], f"optimized-deployments/{new}")
            self.assertTrue((CATALOG / f"{new}.md").is_file())

    def test_catalog_links_resolve(self):
        for page in CATALOG.rglob("*.md"):
            route = page.relative_to(SOURCE).with_suffix("").as_posix()
            for link in re.findall(r'(?:\]\(|href=")(\.[^\s)"]+)', page.read_text()):
                target = urlsplit(urljoin(route, link)).path
                self.assertTrue((SOURCE / f"{target}.md").is_file(), f"{route} links to {link}")
