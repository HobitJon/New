import json
import shutil
from pathlib import Path
from datetime import datetime
from models.skill import Skill

DATA_DIR = Path(__file__).parent.parent / "data"
DATA_FILE = DATA_DIR / "skills.json"


def ensure_data_dir():
    DATA_DIR.mkdir(exist_ok=True)


def save(skills):
    ensure_data_dir()
    data = {"skills": [s.to_dict() for s in skills]}
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


def load():
    ensure_data_dir()
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r") as f:
        data = json.load(f)
    return [Skill.from_dict(s) for s in data.get("skills", [])]


def backup():
    if not DATA_FILE.exists():
        return None
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = DATA_DIR / f"skills_backup_{timestamp}.json"
    shutil.copy2(DATA_FILE, backup_path)
    return backup_path


def find_or_create_skill(skills, name, category="general"):
    for skill in skills:
        if skill.name.lower() == name.lower():
            return skill, skills
    new_skill = Skill(name=name, category=category)
    skills.append(new_skill)
    return new_skill, skills
