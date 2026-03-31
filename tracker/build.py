from datetime import datetime
from models.entry import Entry
from storage.json_store import find_or_create_skill, save
from rich.console import Console

console = Console()


def log_build(skills):
    console.print("\n[bold yellow]--- Log Skill Building ---[/bold yellow]")
    console.print("What did you build or practice?\n")

    skill_name = input("Skill name: ").strip()
    if not skill_name:
        console.print("[red]Skill name cannot be empty.[/red]")
        return skills

    description = input("What did you build/practice? ").strip()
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

    try:
        difficulty = int(input("Difficulty (1-5): ").strip())
        if not 1 <= difficulty <= 5:
            raise ValueError
    except ValueError:
        console.print("[red]Please enter a number between 1 and 5.[/red]")
        return skills

    tags_input = input("Tags (comma-separated, or press Enter to skip): ").strip()
    tags = [t.strip() for t in tags_input.split(",") if t.strip()] if tags_input else []
    tags.append(f"difficulty:{difficulty}")

    entry = Entry(
        date=datetime.now().strftime("%Y-%m-%d"),
        duration_minutes=duration,
        description=description,
        pillar="build",
        tags=tags,
    )

    skill, skills = find_or_create_skill(skills, skill_name)
    skill.entries.append(entry)
    save(skills)

    build_count = sum(1 for e in skill.entries if e.pillar == "build")
    console.print(f"\n[green]Build logged.[/green] [italic]Apply what you learn.[/italic]")
    console.print(f"  {skill.name}: {build_count} builds | {skill.total_hours}h total | Score: {skill.compound_score()}")
    return skills
