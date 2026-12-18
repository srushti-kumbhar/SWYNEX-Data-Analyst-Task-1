#!/usr/bin/env python3
"""SWYNEX Task 1: clean simulated retail transaction records."""
from pathlib import Path
import argparse
import pandas as pd

REQUIRED_COLUMNS = [
    "order_id", "date", "region", "category",
    "quantity", "unit_price", "unit_cost", "returned"
]

def clean_transactions(input_path: Path, output_dir: Path):
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    raw = pd.read_csv(input_path)
    missing_columns = [c for c in REQUIRED_COLUMNS if c not in raw.columns]
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    original_count = len(raw)
    exact_duplicate_mask = raw.duplicated(keep="first")
    exact_duplicates_removed = int(exact_duplicate_mask.sum())
    deduped = raw.loc[~exact_duplicate_mask].copy()

    # An order ID repeated with different field values is ambiguous; do not
    # silently choose one. Quarantine all rows for such an ID.
    conflicting_id_mask = deduped["order_id"].duplicated(keep=False)
    conflicting_ids = deduped.loc[conflicting_id_mask, "order_id"].dropna().unique().tolist()

    parsed_dates = pd.to_datetime(
        deduped["date"], format="%Y-%m-%d", errors="coerce"
    )
    invalid_date_mask = parsed_dates.isna()
    missing_price_mask = deduped["unit_price"].isna()
    quarantine_mask = invalid_date_mask | missing_price_mask | conflicting_id_mask

    work = deduped.copy()
    work["date"] = parsed_dates.dt.strftime("%Y-%m-%d")
    # Normalize whitespace and case for category labels; preserve region values.
    work["category"] = work["category"].astype("string").str.strip().str.title()

    quarantine = work.loc[quarantine_mask].copy()
    quarantine["quarantine_reason"] = ""
    reasons = []
    for idx in quarantine.index:
        row_reasons = []
        if invalid_date_mask.loc[idx]:
            row_reasons.append("invalid_date")
        if missing_price_mask.loc[idx]:
            row_reasons.append("missing_unit_price")
        if conflicting_id_mask.loc[idx]:
            row_reasons.append("conflicting_order_id")
        reasons.append(";".join(row_reasons))
    quarantine["quarantine_reason"] = reasons

    clean = work.loc[~quarantine_mask].copy()
    clean["sales_amount"] = 0.0
    non_returned = clean["returned"].eq(0)
    clean.loc[non_returned, "sales_amount"] = (
        clean.loc[non_returned, "quantity"] * clean.loc[non_returned, "unit_price"]
    )
    # Returned records remain in the clean dataset with sales_amount = 0.
    clean["sales_amount"] = clean["sales_amount"].round(2)

    output_dir.mkdir(parents=True, exist_ok=True)
    clean_path = output_dir / "clean_transactions.csv"
    quarantine_path = output_dir / "quarantined_transactions.csv"
    clean.to_csv(clean_path, index=False)
    quarantine.to_csv(quarantine_path, index=False)

    accepted = len(clean)
    quarantined = len(quarantine)
    quality_rows = [
        ("input_rows", original_count, "Rows read from supplied raw CSV"),
        ("exact_duplicate_rows_removed", exact_duplicates_removed, "Kept first copy of each exact duplicate row"),
        ("rows_after_exact_deduplication", len(deduped), "Input rows minus exact duplicate rows"),
        ("invalid_date_rows_after_deduplication", int(invalid_date_mask.sum()), "Strict YYYY-MM-DD parse failed"),
        ("missing_unit_price_rows_after_deduplication", int(missing_price_mask.sum()), "unit_price is null"),
        ("conflicting_order_id_rows", int(conflicting_id_mask.sum()), "Repeated order_id with non-identical records; quarantined if present"),
        ("quarantined_rows", quarantined, "Union of invalid date, missing price, and conflicting ID rows"),
        ("accepted_clean_rows", accepted, "Rows retained in clean output"),
        ("returned_rows_in_clean_output", int(clean["returned"].eq(1).sum()), "Retained but sales_amount set to 0"),
        ("non_returned_rows_in_clean_output", int(clean["returned"].eq(0).sum()), "sales_amount = quantity × unit_price"),
        ("reconciliation_check", original_count - exact_duplicates_removed - quarantined - accepted, "Must equal 0"),
    ]
    pd.DataFrame(quality_rows, columns=["metric", "value", "notes"]).to_csv(
        output_dir / "quality_log.csv", index=False
    )
    return {
        "input_rows": original_count,
        "exact_duplicates_removed": exact_duplicates_removed,
        "rows_after_dedup": len(deduped),
        "invalid_dates": int(invalid_date_mask.sum()),
        "missing_prices": int(missing_price_mask.sum()),
        "conflicting_id_rows": int(conflicting_id_mask.sum()),
        "quarantined": quarantined,
        "accepted": accepted,
        "reconciliation_difference": original_count - exact_duplicates_removed - quarantined - accepted,
        "clean_path": clean_path,
        "quarantine_path": quarantine_path,
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="retail-sales-raw.csv")
    parser.add_argument("--output-dir", default="output")
    args = parser.parse_args()
    result = clean_transactions(Path(args.input), Path(args.output_dir))
    for key, value in result.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    main()
