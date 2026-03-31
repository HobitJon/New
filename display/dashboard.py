import random
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.columns import Columns
from engine.compound import (
    get_total_compound,
    get_level,
    pillar_balance,
    longest_streak,
    today_summary,
)
from display.charts import pillar_balance_chart

console = Console()

RULES = [
    "Never stop learning.",
    "Build what can't be taken from you.",
    "Learn before it's necessary.",
    "Don't depend on one path.",
    "Focus on leverage, not comfort.",
    "Skill compounds. Everything else fluctuates.",
    "I don't dabble. I commit.",
    "Skills create leverage. Leverage creates options.",
]


def show_dashboard(skills):
    console.print()
    console.rule("[bold]SKILLFORGE DASHBOARD[/bold]")
    console.print()

    total_score = get_total_compound(skills)
    level = get_level(total_score)
    streak = longest_streak(skills)

    streak_display = f"{streak} day{'s' if streak != 1 else ''}"
    if streak >= 7:
        streak_display += " (on fire!)"

    stats_text = (
        f"[bold]Compound Score:[/bold] {total_score:.0f}\n"
        f"[bold]Level:[/bold] {level}\n"
        f"[bold]Longest Streak:[/bold] {streak_display}\n"
        f"[bold]Total Skills:[/bold] {len(skills)}"
    )
    console.print(Panel(stats_text, title="Overview", border_style="blue"))

    if skills:
        pillar_balance_chart(skills)
        console.print()

        top_skills = sorted(skills, key=lambda s: s.compound_score(), reverse=True)[:5]
        table = Table(title="Top Skills", show_header=True)
        table.add_column("Skill", style="bold")
        table.add_column("Hours", justify="right")
        table.add_column("Score", justify="right")
        table.add_column("Streak", justify="right")

        for skill in top_skills:
            table.add_row(
                skill.name,
                str(skill.total_hours),
                str(round(skill.compound_score())),
                f"{skill.get_streak()}d",
            )
        console.print(table)

    today_entries = today_summary(skills)
    if today_entries:
        console.print()
        console.print("[bold]Today's Activity:[/bold]")
        for skill_name, entry in today_entries:
            console.print(f"  [{entry.pillar}] {skill_name}: {entry.description} ({entry.duration_minutes}min)")
    else:
        console.print("\n[dim]No activity logged today. Start now![/dim]")

    percentages, nudges = pillar_balance(skills)
    if nudges:
        console.print()
        for nudge in nudges:
            console.print(f"[yellow]> {nudge}[/yellow]")

    console.print()
    quote = random.choice(RULES)
    console.print(Panel(f"[italic]{quote}[/italic]", border_style="dim"))
    console.print()
