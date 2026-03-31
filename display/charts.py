from datetime import datetime, timedelta
from rich.console import Console
from rich.table import Table
from rich.text import Text

console = Console()


def weekly_chart(skill):
    today = datetime.now()
    days = []
    for i in range(6, -1, -1):
        day = today - timedelta(days=i)
        date_str = day.strftime("%Y-%m-%d")
        label = day.strftime("%a")
        minutes = sum(
            e.duration_minutes for e in skill.entries if e.date == date_str
        )
        days.append((label, minutes))

    table = Table(title=f"Weekly Activity: {skill.name}", show_header=True)
    table.add_column("Day", style="bold", width=5)
    table.add_column("Minutes", justify="right", width=8)
    table.add_column("Chart", width=40)

    max_minutes = max((d[1] for d in days), default=1) or 1
    for label, minutes in days:
        bar_len = int((minutes / max_minutes) * 30) if minutes > 0 else 0
        bar = "#" * bar_len
        color = "green" if minutes > 0 else "dim"
        table.add_row(label, str(minutes), Text(bar, style=color))

    console.print(table)


def pillar_balance_chart(skills):
    totals = {"consume": 0, "build": 0, "leverage": 0}
    for skill in skills:
        for entry in skill.entries:
            totals[entry.pillar] = totals.get(entry.pillar, 0) + entry.duration_minutes

    grand_total = sum(totals.values()) or 1
    colors = {"consume": "cyan", "build": "yellow", "leverage": "green"}
    labels = {"consume": "Consume ", "build": "Build   ", "leverage": "Leverage"}

    table = Table(title="Pillar Balance", show_header=True)
    table.add_column("Pillar", style="bold", width=10)
    table.add_column("Hours", justify="right", width=8)
    table.add_column("Balance", width=40)
    table.add_column("%", justify="right", width=5)

    for pillar in ["consume", "build", "leverage"]:
        minutes = totals[pillar]
        hours = round(minutes / 60, 1)
        pct = round(minutes / grand_total * 100)
        bar_len = int(pct * 0.3)
        bar = "#" * bar_len
        table.add_row(
            labels[pillar],
            str(hours),
            Text(bar, style=colors[pillar]),
            f"{pct}%",
        )

    console.print(table)


def compound_growth_chart(skill):
    if len(skill.entries) < 2:
        console.print(f"[dim]Not enough data for growth chart on {skill.name}.[/dim]")
        return

    entries_by_date = {}
    for entry in sorted(skill.entries, key=lambda e: e.date):
        if entry.date not in entries_by_date:
            entries_by_date[entry.date] = 0
        entries_by_date[entry.date] += entry.value_score()

    cumulative = []
    running = 0
    for date in sorted(entries_by_date.keys()):
        running += entries_by_date[date]
        cumulative.append((date, running))

    table = Table(title=f"Growth Curve: {skill.name}", show_header=True)
    table.add_column("Date", width=12)
    table.add_column("Score", justify="right", width=8)
    table.add_column("Growth", width=40)

    max_score = cumulative[-1][1] if cumulative else 1
    for date, score in cumulative[-10:]:
        bar_len = int((score / max_score) * 30)
        bar = "#" * bar_len
        table.add_row(date, str(round(score)), Text(bar, style="green"))

    console.print(table)
