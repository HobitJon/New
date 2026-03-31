from datetime import datetime


PILLAR_MULTIPLIERS = {
    "consume": 1.0,
    "build": 1.5,
    "leverage": 2.0,
}


class Entry:
    def __init__(self, date, duration_minutes, description, pillar, tags=None):
        self.date = date
        self.duration_minutes = duration_minutes
        self.description = description
        self.pillar = pillar
        self.tags = tags or []

    def value_score(self):
        multiplier = PILLAR_MULTIPLIERS.get(self.pillar, 1.0)
        return self.duration_minutes * multiplier

    def to_dict(self):
        return {
            "date": self.date,
            "duration_minutes": self.duration_minutes,
            "description": self.description,
            "pillar": self.pillar,
            "tags": self.tags,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            date=data["date"],
            duration_minutes=data["duration_minutes"],
            description=data["description"],
            pillar=data["pillar"],
            tags=data.get("tags", []),
        )

    def __repr__(self):
        return f"Entry({self.date}, {self.pillar}, {self.duration_minutes}min)"
