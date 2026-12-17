"""Turn a list of employees into a text report and a CSV summary."""
import csv
from collections import defaultdict
from pathlib import Path


def build_report(employees):
    """Return the report as a string. Works for any Employee subclass."""
    if not employees:
        return "No valid employees to report."
    lines = [f"{'ID':<6}{'Name':<16}{'Role':<12}{'Gross':>10}{'Tax':>10}{'Net':>10}"]
    lines.append("-" * 64)
    totals = defaultdict(float)
    for e in employees:
        lines.append(
            f"{e.emp_id:<6}{e.name:<16}{e.ROLE:<12}"
            f"{e.gross_pay():>10,.2f}{e.tax():>10,.2f}{e.net_pay():>10,.2f}"
        )
        totals[e.ROLE] += e.net_pay()
    lines.append("-" * 64)
    for role, amount in sorted(totals.items()):
        lines.append(f"Net total, {role}: {amount:,.2f}")
    top = max(employees, key=lambda e: e.net_pay())
    lines.append(f"Grand net total: {sum(totals.values()):,.2f}")
    lines.append(f"Top earner: {top.name} ({top.net_pay():,.2f})")
    return "\n".join(lines)


def write_report(employees, out_dir):
    """Save report.txt and payroll.csv into out_dir. Returns both paths."""
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    txt_path, csv_path = out / "report.txt", out / "payroll.csv"
    txt_path.write_text(build_report(employees) + "\n", encoding="utf-8")
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["id", "name", "role", "gross", "tax", "net"])
        for e in employees:
            writer.writerow([e.emp_id, e.name, e.ROLE, e.gross_pay(), e.tax(), e.net_pay()])
    return txt_path, csv_path
