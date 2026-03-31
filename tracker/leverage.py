from datetime import datetime
from models.entry import Entry
from storage.json_store import find_or_create_skill, save
from rich.console import Console

console = Console()

VALUE_TYPES = ["income", "opportunity", "project", "other"]


def log_leverage(skills):
    console.print("\n[bold green]--- Log Value Creation ---[/bold green]")
    console.print("What value did you create from your skills?\n")

    skill_name = input("Skill used: ").strip()
    if not skill_name:
        console.print("[red]Skill name cannot be empty.[/red]")
        return skills

    console.print("Value type: " + ", ".join(f"[bold]{v}[/bold]" for v in VALUE_TYPES))
    value_type = input("Type: ").strip().lower()
    if value_type not in VALUE_TYPES:
        console.print(f"[red]Please choose from: {', '.join(VALUE_TYPES)}[/red]")
        return skills

    description = input("Describe the value created: ").strip()
    if not description:
        console.print("[red]Description cannot be empty.[/red]")
        return skills

    amount = ""
    if value_type == "income":
        amount = input("Amount earned ($): ").strip()

    try:
        duration = int(input("Time spent (minutes): ").strip())
        if duration <= 0:
            raise ValueError
    except ValueError:
        console.print("[red]Please enter a positive number for minutes.[/red]")
        return skills

    tags = [f"type:{value_type}"]
    if amount:
        tags.append(f"amount:{amount}")

    entry = Entry(
        date=datetime.now().strftime("%Y-%m-%d"),
        duration_minutes=duration,
        description=description,
        pillar="leverage",
        tags=tags,
    )

    skill, skills = find_or_create_skill(skills, skill_name)
    skill.entries.append(entry)
    save(skills)

    leverage_hours = sum(e.duration_minutes for e in skill.entries if e.pillar == "leverage") / 60
    console.print(f"\n[green]Leverage logged.[/green] [italic]Turn knowledge into value.[/italic]")
    console.print(f"  {skill.name}: {leverage_hours:.1f}h leveraged | Score: {skill.compound_score()}")
    if amount:
        console.print(f"  Earnings recorded: ${amount}")
    return skills
