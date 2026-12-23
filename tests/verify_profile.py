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
    path = Path("assets/rpg-status-card.svg")
    assert path.exists(), "assets/rpg-status-card.svg does not exist"
    content = path.read_text(encoding="utf-8")
    tree = ET.parse(path)
    root = tree.getroot()
    assert "svg" in root.tag.lower(), "Root element must be <svg>"
    
    # Required RPG elements
    required_keywords = [
        "MUHAMMAD HADID WIRANSETYO",
        "Frontend Engineer",
        "Endurance Runner",
        "Cum Laude",
        "HP", "MP", "STM", "EXP",
        "INT", "DEX", "VIT", "WIS"
    ]
    for kw in required_keywords:
        assert kw in content, f"Missing '{kw}' in rpg-status-card.svg"
    assert "Frontend Architect" not in content, "'Frontend Architect' should be replaced with 'Frontend Engineer'"
    assert "297" not in content, "Stale test count '297' should be removed from rpg-status-card.svg"
    # Location verification
    assert "Semarang, Indonesia" in content, "Missing 'Semarang, Indonesia' in rpg-status-card.svg"
    assert "Yogyakarta, ID" not in content, "'Yogyakarta, ID' should be removed from rpg-status-card.svg"
    
    # Marathon & PB verification
    assert "21.1 / 42.2 km" in content, "Missing Marathon progress 21.1 / 42.2 km in rpg-status-card.svg"
    assert "02:38:15" in content, "Missing PB 02:38:15 in rpg-status-card.svg"

def test_readme_structure():
    path = Path("README.md")
    assert path.exists(), "README.md does not exist"
    content = path.read_text(encoding="utf-8")
    
    sections = [
        "assets/rpg-status-card.svg",
        "assets/pixel-divider.svg",
        "selected projects",
        "inventory",
        "quest",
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
        "fullstack engineer",
        "intervals-icu-mcp",
        "garmin-connect-mcp",
        "linkedin.com/in/hadidwirsty",
        "github-readme-stats-fast.vercel.app",
        "skillicons.dev",
        "02:38:15"
    ]
    for sec in sections:
        assert sec.lower() in content.lower(), f"Missing section/link in README: {sec}"

    assert content.index("assets/rpg-status-card.svg") < content.index("Selected Projects")
    assert content.index("Selected Projects") < content.index("Inventory & Equipment Slots")
        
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
    tests = [test_pixel_divider, test_rpg_status_card, test_readme_structure]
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
