from datetime import datetime, timedelta
from models.entry import Entry


class Skill:
    def __init__(self, name, category="general", entries=None, created_date=None):
        self.name = name
        self.category = category
        self.entries = entries or []
        self.created_date = created_date or datetime.now().strftime("%Y-%m-%d")

    @property
    def total_hours(self):
        total_minutes = sum(e.duration_minutes for e in self.entries)
        return round(total_minutes / 60, 1)

    @property
    def total_score(self):
        return sum(e.value_score() for e in self.entries)

    def get_streak(self):
        if not self.entries:
            return 0
        dates = sorted(set(e.date for e in self.entries), reverse=True)
        today = datetime.now().strftime("%Y-%m-%d")
        if dates[0] != today:
            yesterday = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
            if dates[0] != yesterday:
                return 0
        streak = 1
        for i in range(len(dates) - 1):
            current = datetime.strptime(dates[i], "%Y-%m-%d")
            prev = datetime.strptime(dates[i + 1], "%Y-%m-%d")
            if (current - prev).days == 1:
                streak += 1
            else:
                break
        return streak

    def compound_score(self):
        base = self.total_score
        streak = self.get_streak()
        weeks = max(streak / 7, 0.1)
        consistency = 0.05
        return round(base * (1 + consistency) ** weeks, 1)

    def pillar_breakdown(self):
        breakdown = {"consume": 0, "build": 0, "leverage": 0}
        for entry in self.entries:
            breakdown[entry.pillar] = breakdown.get(entry.pillar, 0) + entry.duration_minutes
        return breakdown

    def to_dict(self):
        return {
            "name": self.name,
            "category": self.category,
            "created_date": self.created_date,
            "entries": [e.to_dict() for e in self.entries],
        }

    @classmethod
    def from_dict(cls, data):
        entries = [Entry.from_dict(e) for e in data.get("entries", [])]
        return cls(
            name=data["name"],
            category=data.get("category", "general"),
            entries=entries,
            created_date=data.get("created_date"),
        )

    def __repr__(self):
        return f"Skill({self.name}, {len(self.entries)} entries, {self.total_hours}h)"
