from pathlib import Path
import re
import shutil

import yaml


ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "source"


def main() -> None:
    toc_path = SOURCE / "_toctree.yml"
    toc = yaml.safe_load(toc_path.read_text())
    toc_path.write_text(
        yaml.safe_dump(
            [
                section
                for section in toc
                if not any(item.get("local") == "optimized-deployments/overview" for item in section.get("sections", []))
            ],
            sort_keys=False,
            allow_unicode=True,
        )
    )

    index_path = SOURCE / "index.md"
    index = re.sub(
        r'  <a\b[^>]*href="\./optimized-deployments/overview"[^>]*>.*?</a>\n',
        "",
        index_path.read_text(),
        flags=re.DOTALL,
    )
    index_path.write_text(index)

    redirects_path = SOURCE / "_redirects.yml"
    redirects = yaml.safe_load(redirects_path.read_text())
    redirects_path.write_text(
        yaml.safe_dump(
            {old: new for old, new in redirects.items() if not new.startswith("optimized-deployments/")},
            sort_keys=False,
        )
    )

    quickstart_path = SOURCE / "quickstart" / "deploy-from-cli.md"
    quickstart_path.write_text(
        re.sub(
            r"^(?:Browse the |For Python requests ).*?\(\.\./optimized-deployments/.*?\n\n",
            "",
            quickstart_path.read_text(),
            flags=re.MULTILINE,
        )
    )

    agents_path = SOURCE / "agents" / "agent-harnesses.md"
    agents = re.sub(
        r" The \[optimized deployments catalog\]\(\.\./optimized-deployments/overview\).*",
        "",
        agents_path.read_text(),
    )
    agents_path.write_text(agents.replace("(../optimized-deployments/deploy-a-model)", "(../quickstart/deploy-from-cli)"))
    shutil.rmtree(SOURCE / "optimized-deployments")


if __name__ == "__main__":
    main()
