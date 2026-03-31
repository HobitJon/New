from datetime import datetime, timedelta


def calculate_compound_score(skill):
    return skill.compound_score()


def get_streak(skill):
    return skill.get_streak()


def get_total_compound(skills):
    return sum(s.compound_score() for s in skills)


def get_level(total_score):
    levels = [
        (0, "Novice"),
        (100, "Apprentice"),
        (500, "Practitioner"),
        (2000, "Expert"),
        (10000, "Master"),
        (50000, "Grandmaster"),
    ]
    title = "Novice"
    for threshold, name in levels:
        if total_score >= threshold:
            title = name
    return title


def pillar_balance(skills):
    totals = {"consume": 0, "build": 0, "leverage": 0}
    for skill in skills:
        for entry in skill.entries:
            totals[entry.pillar] = totals.get(entry.pillar, 0) + entry.duration_minutes

    grand_total = sum(totals.values())
    if grand_total == 0:
        return totals, []

    percentages = {k: round(v / grand_total * 100) for k, v in totals.items()}

    nudges = []
    if percentages["consume"] > 60 and percentages["build"] < 20:
        nudges.append("You consume a lot but rarely build. Apply what you know!")
    if percentages["build"] > 50 and percentages["leverage"] < 10:
        nudges.append("You build often but haven't leveraged it. Time to create value!")
    if percentages["leverage"] > 50 and percentages["consume"] < 15:
        nudges.append("Heavy on leverage, light on learning. Keep feeding the pipeline!")
    if not any(totals.values()):
        nudges.append("No entries yet. Start logging your learning journey!")

    return percentages, nudges


def longest_streak(skills):
    best = 0
    for skill in skills:
        s = skill.get_streak()
        if s > best:
            best = s
    return best


def today_summary(skills):
    today = datetime.now().strftime("%Y-%m-%d")
    today_entries = []
    for skill in skills:
        for entry in skill.entries:
            if entry.date == today:
                today_entries.append((skill.name, entry))
    return today_entries
