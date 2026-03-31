#!/usr/bin/env python3
"""
SkillForge — Personal Skill Compounding Tracker

Based on the philosophy: "Relentless Skill. Infinite Leverage."
Track your learning across three pillars: Consume, Build, Leverage.
Watch your skills compound over time.
"""

from rich.console import Console
from rich.panel import Panel

from storage.json_store import load, save, backup
from tracker.consume import log_consume
from tracker.build import log_build
from tracker.leverage import log_leverage
from display.dashboard import show_dashboard
from display.charts import weekly_chart, compound_growth_chart
from engine.recommend import recommend_next, find_skill_gaps
from engine.compound import get_total_compound, get_level

console = Console()

BANNER = """
[bold white on blue] SKILLFORGE [/bold white on blue]
[bold]Relentless Skill. Infinite Leverage.[/bold]
[italic dim]I build skills that pay forever.[/italic dim]
"""

MENU = """
[bold cyan][1][/bold cyan] Log Learning (Consume)
[bold yellow][2][/bold yellow] Log Building (Build)
[bold green][3][/bold green] Log Leverage (Value)
[bold blue][4][/bold blue] Dashboard
[bold magenta][5][/bold magenta] Weekly Chart
[bold][6][/bold] Growth Chart
[bold][7][/bold] Recommendations
[bold][8][/bold] Skill Gaps
[bold red][9][/bold red] Exit
"""


def select_skill(skills):
    if not skills:
        console.print("[dim]No skills tracked yet.[/dim]")
        return None
    console.print("\nYour skills:")
    for i, skill in enumerate(skills, 1):
        console.print(f"  [{i}] {skill.name} ({skill.total_hours}h)")
    try:
        choice = int(input("Select skill number: ").strip())
        if 1 <= choice <= len(skills):
            return skills[choice - 1]
    except (ValueError, IndexError):
        pass
    console.print("[red]Invalid selection.[/red]")
    return None


def main():
    console.print(BANNER)
    skills = load()

    total = get_total_compound(skills)
    level = get_level(total)
    if skills:
        console.print(f"Welcome back! Level: [bold]{level}[/bold] | Score: {total:.0f} | {len(skills)} skills tracked\n")
    else:
        console.print("Welcome! Start your skill-building journey.\n")

    while True:
        console.print(MENU)
        choice = input("Choose [1-9]: ").strip()

        if choice == "1":
            skills = log_consume(skills)
        elif choice == "2":
            skills = log_build(skills)
        elif choice == "3":
            skills = log_leverage(skills)
        elif choice == "4":
            show_dashboard(skills)
        elif choice == "5":
            skill = select_skill(skills)
            if skill:
                weekly_chart(skill)
        elif choice == "6":
            skill = select_skill(skills)
            if skill:
                compound_growth_chart(skill)
        elif choice == "7":
            recs = recommend_next(skills)
            console.print("\n[bold]Recommendations:[/bold]")
            for rec in recs:
                console.print(f"  > {rec}")
            console.print()
        elif choice == "8":
            gap = find_skill_gaps(skills)
            console.print(f"\n[bold]Skill Gap Analysis:[/bold]\n  {gap}\n")
        elif choice == "9":
            backup()
            console.print("\n[bold]Keep compounding.[/bold] [italic]Skill pays forever.[/italic]\n")
            break
        else:
            console.print("[red]Please enter a number 1-9.[/red]")


if __name__ == "__main__":
    main()
