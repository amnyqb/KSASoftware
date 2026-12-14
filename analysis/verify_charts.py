"""Verify every chart's attribution, separate source and reproducibility. Python 3."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import shutil
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
generators = {
    "plot_ecosystem_absolute.py": {"images/ecosystem-unicorn-counts.svg", "images/ecosystem-startup-counts.svg", "images/ecosystem-vc-funding-totals.svg"},
    "plot_ecosystem_benchmarks.py": {"images/ecosystem-vc-benchmarks.svg", "images/ecosystem-unicorn-benchmarks.svg", "images/ecosystem-software-demand.svg"},
    "plot_github_benchmark.py": {"charts/github-accounts.svg", "charts/github-density.svg"},
    "plot_talent.py": {"images/ai-related-graduates.svg", "images/gcc-ict-graduates.svg"},
    "plot_github_growth.py": {"charts/github-top20-growth.svg", "charts/github-arab-growth.svg"},
    "plot_github_rankings.py": {"charts/saudi-github-rankings.svg", "charts/github-arab-density.svg"},
    "plot_software_international.py": {"images/software-international-exports.svg", "images/software-international-value-added.svg", "images/saudi-computer-telecom-exports.svg"},
    "plot_software_international_legacy.py": {"images/software-international-ict-exports-2024-legacy.svg", "images/software-international-value-added-2020-legacy.svg"},
    "plot_startup_activity.py": {"images/saudi-startup-activity.svg", "images/regional-startup-activity.svg", "images/saudi-startup-sectors.svg"},
    "plot_software_economy.py": {"charts/software-gdp-scale.svg", "charts/software-related-services-trade.svg"},
    "plot_rank_history.py": {"charts/saudi-rank-history.svg"},
}
expected = set().union(*generators.values())
actual = {p.relative_to(root).as_posix() for p in root.rglob("*.svg") if ".git" not in p.parts}
assert actual == expected, f"Update verification coverage: {actual ^ expected}"
for name in sorted(actual):
    svg = ET.parse(root / name).getroot()
    texts = [''.join(t.itertext()) for t in svg.iter('{http://www.w3.org/2000/svg}text')]
    assert texts.count("KSA Software") == 1, name
    assert [t for t in texts if re.search(r"ksa\s+software", t, re.I)] == ["KSA Software"], name
    assert not any(re.search(r"research observatory|analysis and visualization", t, re.I) for t in texts), name
    assert any(t.startswith(("Source:", "Sources:")) and "KSA Software" not in t for t in texts), name
    print(f"PASS attribution and separate source: {name}")
for script in root.glob("analysis/*.py"):
    compile(script.read_text(encoding="utf-8"), str(script), "exec")
    if script.name != Path(__file__).name:
        assert not re.search(r"research observatory|analysis and visualization|KSA SOFTWARE", script.read_text()), script
with tempfile.TemporaryDirectory() as tmp:
    target = Path(tmp)
    shutil.copytree(root / "data", target / "data")
    (target / "analysis").mkdir()
    for script, outputs in generators.items():
        shutil.copyfile(root / "analysis" / script, target / "analysis" / script)
        subprocess.run([sys.executable, str(target / "analysis" / script)], check=True)
        for name in outputs:
            assert (root / name).read_bytes() == (target / name).read_bytes(), f"Regenerate {name}"
        print(f"PASS isolated regeneration: {script}")
talent = (root / "research/talent-and-education.md").read_text()
assert not any(line.startswith('|') for line in talent.splitlines()), "Duplicate talent table"
for path in (root / "README.md", root / "AGENTS.md"):
    assert "exactly" in path.read_text() and "KSA Software" in path.read_text(), path
print("PASS generator syntax, publication instructions and duplicate-table removal")
