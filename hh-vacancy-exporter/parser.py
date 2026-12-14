"""Export one HeadHunter API results page to CSV."""

import argparse
import csv
from pathlib import Path
from typing import Any

import requests

API_URL = "https://api.hh.ru/vacancies"
FIELDS = ("title", "employer", "salary_from", "salary_to", "currency", "url")


def vacancy_row(item: dict[str, Any]) -> dict[str, str | int | None]:
    """Normalize a vacancy, including open-ended and undisclosed salaries."""
    salary = item.get("salary") or {}
    employer = item.get("employer") or {}
    return {
        "title": item.get("name"),
        "employer": employer.get("name"),
        "salary_from": salary.get("from"),
        "salary_to": salary.get("to"),
        "currency": salary.get("currency"),
        "url": item.get("alternate_url"),
    }


def main() -> None:
    """Parse arguments, fetch a results page and write a UTF-8 CSV."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", default="Python")
    parser.add_argument("--output", type=Path, default=Path("vacancies.csv"))
    args = parser.parse_args()
    response = requests.get(
        API_URL, params={"text": args.query, "per_page": 50}, timeout=15
    )
    response.raise_for_status()
    rows = (vacancy_row(item) for item in response.json()["items"])
    with args.output.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
