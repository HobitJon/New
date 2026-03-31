from datetime import datetime, timedelta
from collections import defaultdict


def recommend_next(skills):
    if not skills:
        return ["Start by logging your first learning session! Use 'Log Learning' to begin."]

    recommendations = []
    today = datetime.now()

    for skill in skills:
        if not skill.entries:
            continue

        pillar_counts = defaultdict(int)
        for entry in skill.entries:
            pillar_counts[entry.pillar] += entry.duration_minutes

        consume = pillar_counts.get("consume", 0)
        build = pillar_counts.get("build", 0)
        leverage = pillar_counts.get("leverage", 0)

        if consume > 0 and build == 0:
            recommendations.append(
                f"[{skill.name}] You've studied but never practiced. Time to build something!"
            )
        elif consume > build * 3:
            recommendations.append(
                f"[{skill.name}] Heavy on theory. Try applying what you've learned."
            )

        if build > 0 and leverage == 0:
            recommendations.append(
                f"[{skill.name}] You've built skills but haven't created value yet. Look for opportunities to leverage!"
            )

        dates = [e.date for e in skill.entries]
        if dates:
            last_date = max(dates)
            last = datetime.strptime(last_date, "%Y-%m-%d")
            days_since = (today - last).days
            if days_since >= 7:
                recommendations.append(
                    f"[{skill.name}] Inactive for {days_since} days. Don't break the chain!"
                )
            elif days_since >= 3:
                recommendations.append(
                    f"[{skill.name}] {days_since} days since last session. Stay consistent!"
                )

    if not recommendations:
        recommendations.append("You're on track! Keep stacking skills daily.")

    return recommendations


def find_skill_gaps(skills):
    total = {"consume": 0, "build": 0, "leverage": 0}
    for skill in skills:
        for entry in skill.entries:
            total[entry.pillar] += entry.duration_minutes

    if not any(total.values()):
        return "No data yet. Start logging to discover your patterns."

    weakest = min(total, key=total.get)
    pillar_names = {
        "consume": "Knowledge Consumption (reading, courses, studying)",
        "build": "Skill Building (projects, practice, coding)",
        "leverage": "Value Creation (income, opportunities, deliverables)",
    }

    return f"Your weakest pillar is: {pillar_names[weakest]}. Focus here to balance your growth."
