#!/usr/bin/env python3
"""Parse README.md into docs/papers.json for the Interactive Paper Explorer."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README_PATH = ROOT / "README.md"
OUT_PATH = ROOT / "docs" / "papers.json"

MITIGATION_MAP = {
    "Training, Alignment & Data Curation": "Training & Data",
    "Decoding Strategies": "Decoding Strategies",
    "Attention, Feature & Architecture Intervention": "Attention & Architecture",
    "External Augmentation, Prompting & Verification": "External Aug & Verification",
}


def clean_md(text: str) -> str:
    text = text.strip()
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"\*(.+?)\*", r"\1", text)
    text = re.sub(r"`(.+?)`", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", text)
    return re.sub(r"\s+", " ", text).strip()


def extract_year(date_str: str, venue_str: str) -> int:
    m = re.search(r"\b(20\d{2})\b", date_str or "")
    if m:
        return int(m.group(1))
    m = re.search(r"['’](\d{2})", venue_str or "")
    if m:
        return 2000 + int(m.group(1))
    m = re.search(r"\b(20\d{2})\b", venue_str or "")
    if m:
        return int(m.group(1))
    return 2026


def is_peer_reviewed(venue_str: str) -> bool:
    v = (venue_str or "").lower().strip()
    if not v or v == "n/a":
        return False
    if v.startswith("arxiv") or "preprint" in v:
        return False
    return True


def normalize_date_sort(date_str: str, year: int) -> str:
    m = re.match(r"^(\d{4})\.(\d{1,2})(?:\.(\d{1,2}))?", (date_str or "").strip())
    if m:
        y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3) or 1)
        return f"{y:04d}-{mo:02d}-{d:02d}"
    return f"{year:04d}-01-01"


def main() -> None:
    lines = README_PATH.read_text(encoding="utf-8").splitlines()

    papers = []
    mode = None  # "causes", "mitigation", "benchmark", "survey"
    subcat = ""
    pid = 1
    updated_str = "2026-12-27"

    # Extract last updated date if present in README caption
    full_text = "\n".join(lines)
    um = re.search(r"last updated ([A-Za-z]+ \d{4})", full_text, re.I)
    if um:
        updated_str = um.group(1)

    survey_re = re.compile(
        r"^\d+\.\s+(?:\*\*)?\[([^\]]+)\]\(([^)]+)\)(?:\*\*)?\s*\((.+?)\)(?:\*\*)?\s*$"
    )
    table_link_re = re.compile(r"^\[([^\]]+)\]\(([^)]+)\)")

    for raw in lines:
        line = raw.strip()

        if line.startswith("<summary>"):
            plain = re.sub(r"<[^>]+>", "", line)
            matched = False
            if "Hallucination Causes, Attribution" in plain:
                mode = "causes"
                subcat = "Causes & Diagnostics"
                matched = True
            if not matched:
                for key, label in MITIGATION_MAP.items():
                    if key in plain:
                        mode = "mitigation"
                        subcat = label
                        matched = True
                        break
            if not matched and "Comprehensive Benchmark List" in plain:
                mode = "benchmark"
                subcat = "Benchmarks"
            continue

        if line == "</details>":
            mode = None
            continue

        if line.startswith("## 📚 Surveys & Reviews"):
            mode = "survey"
            subcat = "Surveys & Reviews"
            continue

        if mode == "survey" and line.startswith("## "):
            mode = None
            continue

        if mode == "survey" and line.startswith("### "):
            subcat = re.sub(r"^###\s+[IVX]+\.\s*", "", line).strip()
            continue

        if mode in ("causes", "mitigation", "benchmark") and line.startswith("| ["):
            cols = [c.strip() for c in line.strip("|").split("|")]
            m = table_link_re.match(cols[0])
            if not m:
                continue
            title, url = m.group(1).strip(), m.group(2).strip()
            if mode == "causes":
                venue = clean_md(cols[1]) if len(cols) > 1 else ""
                date = clean_md(cols[2]) if len(cols) > 2 else ""
                summary = clean_md(cols[3]) if len(cols) > 3 else ""
                year = extract_year(date, venue)
                papers.append({
                    "id": pid,
                    "title": title,
                    "url": url,
                    "category": "Causes & Analysis",
                    "subcategory": "Causes & Diagnostics",
                    "venue": venue or "arXiv",
                    "year": year,
                    "date": date,
                    "date_sort": normalize_date_sort(date, year),
                    "summary": summary,
                    "peer_reviewed": is_peer_reviewed(venue),
                    "task": "",
                    "metric": "",
                })
                pid += 1
            elif mode == "mitigation":
                venue = clean_md(cols[1]) if len(cols) > 1 else ""
                date = clean_md(cols[2]) if len(cols) > 2 else ""
                summary = clean_md(cols[3]) if len(cols) > 3 else ""
                year = extract_year(date, venue)
                papers.append({
                    "id": pid,
                    "title": title,
                    "url": url,
                    "category": "Mitigation",
                    "subcategory": subcat,
                    "venue": venue or "arXiv",
                    "year": year,
                    "date": date,
                    "date_sort": normalize_date_sort(date, year),
                    "summary": summary,
                    "peer_reviewed": is_peer_reviewed(venue),
                    "task": "",
                    "metric": "",
                })
                pid += 1
            else:
                venue = clean_md(cols[1]) if len(cols) > 1 else ""
                date = clean_md(cols[2]) if len(cols) > 2 else ""
                size = clean_md(cols[3]) if len(cols) > 3 else ""
                task = clean_md(cols[4]) if len(cols) > 4 else ""
                metric = clean_md(cols[5]) if len(cols) > 5 else ""
                focus = clean_md(cols[9]) if len(cols) > 9 else ""
                types = []
                if len(cols) > 6 and "✅" in cols[6]:
                    types.append("Object")
                if len(cols) > 7 and "✅" in cols[7]:
                    types.append("Attribute")
                if len(cols) > 8 and "✅" in cols[8]:
                    types.append("Relation")
                bits = []
                if size and size != "N/A":
                    bits.append(f"Size: {size}")
                if types:
                    bits.append("Covers: " + ", ".join(types))
                if focus and focus != "❌":
                    bits.append(f"Focus: {focus}")
                if len(cols) > 10 and "✅" in cols[10]:
                    bits.append("LLM-Free")
                if len(cols) > 11 and "✅" in cols[11]:
                    bits.append("Human-Ann-Free")
                summary = " · ".join(bits) if bits else "Evaluation benchmark for MLLM hallucination."
                year = extract_year(date, venue)
                papers.append({
                    "id": pid,
                    "title": title,
                    "url": url,
                    "category": "Benchmark",
                    "subcategory": task or "Benchmark",
                    "venue": venue or "arXiv",
                    "year": year,
                    "date": date,
                    "date_sort": normalize_date_sort(date, year),
                    "summary": summary,
                    "peer_reviewed": is_peer_reviewed(venue),
                    "task": task,
                    "metric": metric,
                })
                pid += 1

        elif mode == "survey":
            m = survey_re.match(line)
            if m:
                title, url, meta = m.group(1).strip(), m.group(2).strip(), clean_md(m.group(3))
                date_m = re.search(r"\b(\d{4}\.\d{2}\.\d{2})\b", meta)
                date = date_m.group(1) if date_m else meta
                if "," in meta:
                    venue = meta.split(",")[0].strip()
                elif re.match(r"^\d{4}\.\d{2}", meta):
                    venue = f"arXiv'{meta[2:4]}"
                else:
                    venue = "Survey"
                year = extract_year(date, venue)
                if "Foundations" in subcat:
                    short_sub = "LLM Foundations"
                elif "Core Surveys" in subcat:
                    short_sub = "MLLM / VLM Core"
                elif "Evaluation" in subcat:
                    short_sub = "Eval & Detection"
                elif "Mitigation" in subcat:
                    short_sub = "Mitigation & RAG"
                elif "Domain-Specific" in subcat:
                    short_sub = "Domain & Novel"
                else:
                    short_sub = subcat
                papers.append({
                    "id": pid,
                    "title": title,
                    "url": url,
                    "category": "Survey",
                    "subcategory": short_sub,
                    "venue": venue,
                    "year": year,
                    "date": date,
                    "date_sort": normalize_date_sort(date, year),
                    "summary": f"Survey section: {subcat}.",
                    "peer_reviewed": is_peer_reviewed(venue),
                    "task": "",
                    "metric": "",
                })
                pid += 1

    counts = {
        "total": len(papers),
        "causes": sum(1 for p in papers if p["category"] == "Causes & Analysis"),
        "mitigation": sum(1 for p in papers if p["category"] == "Mitigation"),
        "benchmark": sum(1 for p in papers if p["category"] == "Benchmark"),
        "survey": sum(1 for p in papers if p["category"] == "Survey"),
    }
    print("Parsed counts:", counts)
    assert counts["total"] >= 500, f"Unexpectedly low paper count: {counts['total']}"
    assert counts["causes"] >= 1, "No Causes & Analysis entries parsed"
    assert counts["mitigation"] >= 1, "No Mitigation entries parsed"
    assert counts["benchmark"] >= 1, "No Benchmark entries parsed"
    assert counts["survey"] >= 1, "No Survey entries parsed"
    for p in papers:
        assert p["title"] and p["url"], f"Empty title or url: {p}"

    payload = {
        "updated": updated_str,
        "counts": counts,
        "papers": papers,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({OUT_PATH.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
