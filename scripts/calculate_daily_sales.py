from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path


DEFAULT_PRODUCT_NAME = "Pink Morsels"


def _matches_product_name(product_name: str, target_product_name: str) -> bool:
    normalized_product = " ".join(product_name.split()).lower().replace("morsels", "morsel")
    normalized_target = " ".join(target_product_name.split()).lower().replace("morsels", "morsel")
    return normalized_product == normalized_target


def generate_sales_report(
    data_dir: str | Path | None = None,
    output_path: str | Path | None = None,
    product_name: str = DEFAULT_PRODUCT_NAME,
) -> Path:
    """Generate a daily sales report for the requested product and write it to disk."""
    base_dir = Path(data_dir or Path(__file__).resolve().parents[1] / "data")
    output_file = Path(output_path or base_dir.parent / "sales_report.csv")

    sales_by_day_region: dict[tuple[str, str], float] = defaultdict(float)

    for csv_path in sorted(base_dir.glob("*.csv")):
        with csv_path.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                if not _matches_product_name(row.get("product", ""), product_name):
                    continue

                date = row.get("date", "").strip()
                region = row.get("region", "").strip()
                quantity = float(row.get("quantity", 0) or 0)
                price = float(str(row.get("price", "0")).replace("$", ""))

                sales_by_day_region[(date, region)] += quantity * price

    output_file.parent.mkdir(parents=True, exist_ok=True)
    with output_file.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["Sales", "Date", "Region"])
        for (date, region), sale in sorted(sales_by_day_region.items()):
            writer.writerow([f"{sale:.2f}", date, region, ])

    return output_file


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate a daily sales report for a specific product from CSV files.",
    )
    parser.add_argument(
        "--product",
        dest="product_name",
        default=DEFAULT_PRODUCT_NAME,
        help="Product name to filter by (default: %(default)s)",
    )
    parser.add_argument(
        "--data-dir",
        default=None,
        help="Directory containing the CSV files (default: workspace data folder)",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Path to the report file to write (default: sales_report in the workspace root)",
    )
    return parser


if __name__ == "__main__":
    args = build_parser().parse_args()
    generate_sales_report(data_dir=args.data_dir, output_path=args.output, product_name=args.product_name)
