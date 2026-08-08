#!/usr/bin/env python3
"""Verify the OBTC REAP paper-support dataset.

This script intentionally uses only the Python standard library so the paper
support package can be checked on a clean machine.  It verifies checksums,
source aggregate consistency, derived key metrics, tax-threshold tables, and
figure metadata.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any


SATS_PER_OBTC = 100_000_000
SNAPSHOT_HEIGHT = 953697
SNAPSHOT_HASH = "000000000000000000007d757abafccff42ee3f40ff19cfbd00e778b47be7a5a"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def read_json(path: Path) -> Any:
    with path.open() as f:
        return json.load(f)


def read_csv_dicts(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def read_int_csv_dicts(path: Path) -> list[dict[str, int]]:
    rows: list[dict[str, int]] = []
    with path.open(newline="") as f:
        for row in csv.DictReader(f):
            rows.append({k: int(v) for k, v in row.items()})
    return rows


def read_per_block(path: Path) -> list[dict[str, int]]:
    rows: list[dict[str, int]] = []
    with gzip.open(path, "rt", newline="") as f:
        for row in csv.DictReader(f):
            rows.append({k: int(v) for k, v in row.items()})
    return rows


def verify_sha256sums(directory: Path) -> int:
    sums = directory / "SHA256SUMS"
    require(sums.exists(), f"missing {sums}")
    checked = 0
    for line_no, line in enumerate(sums.read_text().splitlines(), start=1):
        if not line.strip():
            continue
        try:
            want, rel = line.split(None, 1)
        except ValueError as exc:
            raise AssertionError(f"bad SHA256SUMS line {line_no} in {sums}") from exc
        rel = rel.strip()
        if rel.startswith("./"):
            rel = rel[2:]
        path = directory / rel
        require(path.exists(), f"checksum target missing: {path}")
        got = sha256(path)
        require(got == want, f"checksum mismatch for {path}: got {got}, want {want}")
        checked += 1
    return checked


def coin_string(sats: int) -> str:
    return f"{sats / SATS_PER_OBTC:.8f}"


def calculate_metrics(rows: list[dict[str, int]], manifest: dict[str, Any], summary: dict[str, Any]) -> dict[str, Any]:
    start = rows[0]["reap_height"]
    end = rows[-1]["reap_height"]
    first_zero = next(row for row in rows if row["remaining_backlog"] == 0)
    last_nonzero_expiry = max(row["reap_height"] for row in rows if row["expired_inputs"] > 0)

    for row in rows:
        row["est_weight"] = (
            40
            + (row["dust_inputs"] + row["normal_inputs"]) * 164
            + row["normal_inputs"] * 172
            + 120
        )

    selected_total = sum(row["selected_inputs"] for row in rows)
    expired_total = sum(row["expired_inputs"] for row in rows)
    tax_total = sum(row["tax_total_sat"] for row in rows)
    refund_total = sum(row["refund_total_sat"] for row in rows)
    dust_inputs = sum(row["dust_inputs"] for row in rows)
    normal_inputs = sum(row["normal_inputs"] for row in rows)
    dust_tax = sum(row["dust_tax_sat"] for row in rows)

    return {
        "snapshot_height": manifest["snapshot_height"],
        "snapshot_hash": manifest["snapshot_hash"],
        "source_utxo_rows": manifest["row_count"],
        "source_amount_sat": manifest["sum_amount_sat"],
        "source_amount_obtc": coin_string(manifest["sum_amount_sat"]),
        "skipped_immature_coinbase_count": manifest.get("skipped_immature_coinbase_count", 0),
        "duplicate_outpoint_count": manifest["duplicate_outpoint_count"],
        "missing_amount_count": manifest["missing_amount_count"],
        "order_violation_count": manifest["order_violation_count"],
        "first_expiry_height": manifest["first_expiry_height"],
        "last_expiry_height": manifest["last_expiry_height"],
        "reap_start_height": summary["reap_start_height"],
        "first_reap_height": start,
        "last_reap_height": end,
        "reap_blocks_emitted": len(rows),
        "reap_height_span": end - start + 1,
        "selected_inputs_total": selected_total,
        "expired_inputs_total": expired_total,
        "tax_total_sat": tax_total,
        "tax_total_obtc": coin_string(tax_total),
        "refund_total_sat": refund_total,
        "refund_total_obtc": coin_string(refund_total),
        "dust_inputs_total": dust_inputs,
        "normal_inputs_total": normal_inputs,
        "dust_input_share": f"{dust_inputs / selected_total:.12f}",
        "dust_tax_sat": dust_tax,
        "dust_tax_obtc": coin_string(dust_tax),
        "dust_tax_share": f"{dust_tax / tax_total:.12f}",
        "max_remaining_backlog": max(row["remaining_backlog"] for row in rows),
        "first_zero_backlog_height": first_zero["reap_height"],
        "blocks_until_first_zero_backlog": first_zero["reap_height"] - start + 1,
        "last_height_with_new_expiry": last_nonzero_expiry,
        "tail_blocks_after_last_new_expiry": end - last_nonzero_expiry,
        "zero_selected_blocks": sum(1 for row in rows if row["selected_inputs"] == 0),
        "blocks_with_backlog_and_selected_lt_256": sum(
            1 for row in rows if row["remaining_backlog"] > 0 and row["selected_inputs"] < 256
        ),
        "blocks_with_neither_tier_full_while_backlog": sum(
            1
            for row in rows
            if row["remaining_backlog"] > 0
            and row["dust_inputs"] < 1024
            and row["normal_inputs"] < 256
        ),
        "max_est_weight": max(row["est_weight"] for row in rows),
        "blocks_over_400000_est_weight": sum(1 for row in rows if row["est_weight"] > 400_000),
        "zero_tax_blocks": sum(1 for row in rows if row["tax_total_sat"] == 0),
        "selected_inputs_in_zero_tax_blocks": sum(
            row["selected_inputs"] for row in rows if row["tax_total_sat"] == 0
        ),
    }


def verify_key_metrics(path: Path, expected: dict[str, Any]) -> None:
    rows = read_csv_dicts(path)
    observed = {row["metric"]: row["value"] for row in rows}
    for key, value in expected.items():
        if key.endswith("_days_at_10m") or key.endswith("_years_at_10m"):
            continue
        if key not in observed:
            continue
        require(str(observed[key]) == str(value), f"metric mismatch for {key}: got {observed[key]}, want {value}")


def verify_tax_thresholds(path: Path, rows: list[dict[str, int]]) -> None:
    observed = read_csv_dicts(path)
    for row in observed:
        threshold = int(row["tax_threshold_sat"])
        subset = [item for item in rows if item["tax_total_sat"] >= threshold]
        block_count = len(subset)
        selected_inputs = sum(item["selected_inputs"] for item in subset)
        tax_total_sat = sum(item["tax_total_sat"] for item in subset)
        require(int(row["block_count"]) == block_count, f"threshold {threshold} block_count mismatch")
        require(int(row["selected_inputs"]) == selected_inputs, f"threshold {threshold} selected_inputs mismatch")
        require(int(row["tax_total_sat"]) == tax_total_sat, f"threshold {threshold} tax_total mismatch")


def verify_figures(fig_dir: Path) -> int:
    manifest = read_json(fig_dir / "figures-manifest.json")
    count = 0
    for entry in manifest["figures"]:
        require(entry["file"] != "SHA256SUMS", "figures-manifest.json must not include SHA256SUMS")
        require(entry["file"] != "figures-manifest.json", "figures-manifest.json must not include itself")
        path = fig_dir / entry["file"]
        require(path.exists(), f"missing figure manifest entry {path}")
        require(path.stat().st_size == entry["size_bytes"], f"figure size mismatch: {path}")
        require(sha256(path) == entry["sha256"], f"figure sha256 mismatch: {path}")
        if path.suffix == ".svg":
            ET.parse(path)
        count += 1
    return count


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-report", action="store_true", help="write deterministic verification report JSON")
    args = parser.parse_args()

    paper_dir = Path(__file__).resolve().parent
    export_dir = paper_dir.parent
    fig_dir = paper_dir / "figures"

    manifest = read_json(export_dir / f"utxo-expiry-snapshot-{SNAPSHOT_HEIGHT}-{SNAPSHOT_HASH}.manifest.json")
    summary = read_json(export_dir / f"reap-preview-aggregate-summary-{SNAPSHOT_HEIGHT}-{SNAPSHOT_HASH}.json")
    per_block = read_per_block(export_dir / f"reap-preview-per-block-{SNAPSHOT_HEIGHT}-{SNAPSHOT_HASH}.csv.gz")

    require(manifest["snapshot_height"] == SNAPSHOT_HEIGHT, "unexpected manifest snapshot height")
    require(summary["snapshot_height"] == SNAPSHOT_HEIGHT, "unexpected summary snapshot height")
    require(manifest["snapshot_hash"] == SNAPSHOT_HASH, "unexpected manifest snapshot hash")
    require(summary["snapshot_hash"] == SNAPSHOT_HASH, "unexpected summary snapshot hash")
    require(summary["utxo_row_count"] == manifest["row_count"], "summary/manifest row count mismatch")
    require(summary["selected_inputs"] == manifest["row_count"], "summary selected input count mismatch")
    require(summary["expired_inputs"] == manifest["row_count"], "summary expired input count mismatch")

    checked = {
        "export_sha256_entries": verify_sha256sums(export_dir),
        "paper_sha256_entries": verify_sha256sums(paper_dir),
        "figure_sha256_entries": verify_sha256sums(fig_dir),
    }

    calculated = calculate_metrics(per_block, manifest, summary)
    verify_key_metrics(paper_dir / f"paper-support-key-metrics-{SNAPSHOT_HEIGHT}.csv", calculated)
    verify_tax_thresholds(paper_dir / f"paper-support-tax-thresholds-{SNAPSHOT_HEIGHT}.csv", per_block)
    checked["figure_manifest_entries"] = verify_figures(fig_dir)

    require(calculated["selected_inputs_total"] == summary["selected_inputs"], "per-block selected total mismatch")
    require(calculated["expired_inputs_total"] == summary["expired_inputs"], "per-block expired total mismatch")
    require(calculated["tax_total_sat"] == summary["tax_total_sat"], "per-block tax total mismatch")
    require(calculated["refund_total_sat"] == summary["refund_total_sat"], "per-block refund total mismatch")
    require(calculated["max_remaining_backlog"] == summary["max_remaining_backlog"], "max backlog mismatch")
    require(calculated["blocks_over_400000_est_weight"] == 0, "unexpected block over REAP weight budget")
    require(calculated["zero_selected_blocks"] == 0, "unexpected zero-selection REAP block")

    report = {
        "status": "ok",
        "snapshot_height": SNAPSHOT_HEIGHT,
        "snapshot_hash": SNAPSHOT_HASH,
        "checks": checked,
        "core_metrics": {
            "source_utxo_rows": calculated["source_utxo_rows"],
            "reap_blocks_emitted": calculated["reap_blocks_emitted"],
            "selected_inputs_total": calculated["selected_inputs_total"],
            "tax_total_sat": calculated["tax_total_sat"],
            "tax_total_obtc": calculated["tax_total_obtc"],
            "max_est_weight": calculated["max_est_weight"],
            "blocks_over_400000_est_weight": calculated["blocks_over_400000_est_weight"],
            "zero_selected_blocks": calculated["zero_selected_blocks"],
        },
    }

    if args.write_report:
        report_path = paper_dir / f"paper-support-verification-{SNAPSHOT_HEIGHT}.json"
        report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")

    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"verification failed: {exc}", file=sys.stderr)
        raise
