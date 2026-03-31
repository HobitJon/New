from datetime import datetime
from models.entry import Entry
from storage.json_store import find_or_create_skill, save
from rich.console import Console

console = Console()


def log_consume(skills):
    console.print("\n[bold cyan]--- Log Knowledge Consumption ---[/bold cyan]")
    console.print("What did you study? (book, course, article, video, etc.)\n")

    skill_name = input("Skill name: ").strip()
    if not skill_name:
        console.print("[red]Skill name cannot be empty.[/red]")
        return skills

    description = input("What did you study? ").strip()
    if not description:
        console.print("[red]Description cannot be empty.[/red]")
        return skills

    try:
        duration = int(input("Time spent (minutes): ").strip())
        if duration <= 0:
            raise ValueError
    except ValueError:
        console.print("[red]Please enter a positive number for minutes.[/red]")
        return skills

    tags_input = input("Tags (comma-separated, or press Enter to skip): ").strip()
    tags = [t.strip() for t in tags_input.split(",") if t.strip()] if tags_input else []

    entry = Entry(
        date=datetime.now().strftime("%Y-%m-%d"),
        duration_minutes=duration,
        description=description,
        pillar="consume",
        tags=tags,
    )

    skill, skills = find_or_create_skill(skills, skill_name)
    skill.entries.append(entry)
    save(skills)

    console.print(f"\n[green]Knowledge logged.[/green] [italic]Skill compounds.[/italic]")
    console.print(f"  {skill.name}: {skill.total_hours}h total | Score: {skill.compound_score()}")
    return skills
