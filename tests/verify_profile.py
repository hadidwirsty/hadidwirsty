import sys
import xml.etree.ElementTree as ET
from pathlib import Path

def test_pixel_divider():
    path = Path("assets/pixel-divider.svg")
    assert path.exists(), "assets/pixel-divider.svg does not exist"
    tree = ET.parse(path)
    root = tree.getroot()
    assert "svg" in root.tag.lower(), "Root element must be <svg>"
    # Check width/height/viewBox
    assert "viewBox" in root.attrib or ("width" in root.attrib and "height" in root.attrib), "Must have viewBox or dimensions"

def test_rpg_status_card():
    for suffix, size in [("", "840 336"), ("-mobile", "600 420")]:
        path = Path(f"assets/rpg-status-card{suffix}.svg")
        root = ET.parse(path).getroot()
        assert root.attrib["viewBox"] == f"0 0 {size}"
        labels = " ".join(node.text for node in root.findall("{*}text"))
        for label in ["Muhammad Hadid Wiransetyo", "Frontend Engineer", "10 enterprise web applications", "React · Next.js · TypeScript", "semarang"]:
            assert label.lower() in labels.lower(), (path, label)
        assert "Frontend Architect" not in labels
        assert "Yogyakarta, ID" not in labels


def test_projects():
    content = Path("README.md").read_text()
    for index, (slug, name) in enumerate([
        ("hiblow-fleet", "HiBlow Fleet"), ("netmonk", "Netmonk Analytics"),
        ("caterine-cm", "Caterine"), ("koridor", "Koridor")
    ], 1):
        image = Path(f"assets/{slug}.jpg")
        assert image.is_file() and f'src="{image}"' in content
        assert f"<h3>0{index} · {name}</h3>" in content
    ET.parse("assets/greeting.svg")


def test_readme_structure():
    path = Path("README.md")
    assert path.exists(), "README.md does not exist"
    content = path.read_text(encoding="utf-8")

    sections = [
        "assets/rpg-status-card.svg",
        "assets/pixel-divider.svg",
        "selected projects",
        "assets/rpg-status-card-mobile.svg",
        "including in Jakarta",
        "hiblow-fleet",
        "koridor",
        "caterine",
        "37 document types",
        "cum laude",
        "sep 2020 – jul 2024",
        "issued jun 2025",
        "nuxt 2",
        "41 tools",
        "frontend engineer",
        "full-stack opportunities",
        "intervals-icu-mcp",
        "garmin-connect-mcp",
        "linkedin.com/in/hadidwirsty",
        "github-readme-stats-fast.vercel.app",
        "CV-2026.pdf",
        "Portfolio-Highlights-2026.pdf",
        "Portfolio-2026.pdf#page=13",
        "02:38:15"
    ]
    for sec in sections:
        assert sec.lower() in content.lower(), f"Missing section/link in README: {sec}"

    assert content.index("assets/rpg-status-card.svg") < content.index("Selected Projects")
    assert content.index("Selected Projects") < content.index("Professional Experience") < content.index("Technical Skills")

    # NDA & Audit Accuracy checks
    forbidden_terms = [
        "momiji",
        "tumbuhin",
        "command post",
        "posko",
        "rank #1",
        "@react-pdf",
        "form builder",
        "297 tests",
        "297+",
        "100% rsc",
        "issued jul 2025",
        "sep 2020 – aug 2024",
        "frontend architect",
    ]
    for term in forbidden_terms:
        assert term not in content.lower(), f"Forbidden/stale term '{term}' found in README.md"
    assert "ipk" not in content.lower(), "GPA/IPK should not be displayed in README.md"

if __name__ == "__main__":
    tests = [test_pixel_divider, test_rpg_status_card, test_projects, test_readme_structure]
    results = {}
    for t in tests:
        try:
            t()
            results[t.__name__] = "PASS"
            print(f"PASS: {t.__name__}")
        except AssertionError as e:
            results[t.__name__] = f"FAIL: {e}"
            print(f"FAIL: {t.__name__} -> {e}")
        except Exception as e:
            results[t.__name__] = f"ERROR: {e}"
            print(f"ERROR: {t.__name__} -> {e}")

    failed = [k for k, v in results.items() if not v.startswith("PASS")]
    if failed:
        sys.exit(1)
    else:
        sys.exit(0)
