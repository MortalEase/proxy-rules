"""Generate Clash (Mihomo) YAML and sing-box (Karing) JSON rule-sets from rules-source.json."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = json.loads((ROOT / "rules-source.json").read_text(encoding="utf-8"))

CLASH_DIR = ROOT / "clash"
SINGBOX_DIR = ROOT / "singbox"
CLASH_DIR.mkdir(exist_ok=True)
SINGBOX_DIR.mkdir(exist_ok=True)

MAPPING = [
    ("ai_fixed_ip", "ai-fixed-ip"),
    ("direct_extra", "direct-extra"),
    ("fast_dl", "fast-dl"),
]

for key, slug in MAPPING:
    group = SRC[key]
    domains = group.get("domain", [])
    suffixes = group.get("domain_suffix", [])
    cidrs = group.get("ip_cidr", [])

    lines = [
        f"# {group.get('description', slug)}",
        "payload:",
    ]
    for d in domains:
        lines.append(f"  - DOMAIN,{d}")
    for s in suffixes:
        lines.append(f"  - DOMAIN-SUFFIX,{s}")
    for c in cidrs:
        lines.append(f"  - IP-CIDR,{c},no-resolve")
    (CLASH_DIR / f"{slug}.yaml").write_text("\n".join(lines) + "\n", encoding="utf-8")

    rule_obj = {}
    if domains:
        rule_obj["domain"] = domains
    if suffixes:
        rule_obj["domain_suffix"] = suffixes
    if cidrs:
        rule_obj["ip_cidr"] = cidrs
    sb_doc = {"version": 2, "rules": [rule_obj]}
    (SINGBOX_DIR / f"{slug}.json").write_text(
        json.dumps(sb_doc, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

print("Generated Clash YAML and sing-box JSON rule-sets successfully.")
