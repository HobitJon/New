# SkillForge

**Relentless Skill. Infinite Leverage.**

A personal skill compounding tracker built on the philosophy that *skill compounds — everything else fluctuates.*

## What is SkillForge?

SkillForge is a command-line tool that tracks your learning journey across three pillars:

| Pillar | What You Track | Score Multiplier |
|--------|---------------|-----------------|
| **Consume** | Books, courses, articles, videos | 1.0x |
| **Build** | Projects, practice, coding | 1.5x |
| **Leverage** | Income, opportunities, deliverables | 2.0x |

Your skills earn a **compound score** that grows exponentially with consistency — rewarding daily practice over sporadic bursts.

## The Edge

```
Knowledge → Skill → Value → Income → Freedom
```

## Installation

```bash
pip install -r requirements.txt
python skillforge.py
```

### Dependencies

- `rich` — Beautiful terminal output
- `questionary` — Interactive CLI prompts
- `textblob` — Lightweight NLP for recommendations

## Usage

Run the app and use the menu to:

1. **Log Learning** — Record study sessions (books, courses, research)
2. **Log Building** — Record practice sessions (projects, coding, experiments)
3. **Log Leverage** — Record value created (income, opportunities, deliverables)
4. **Dashboard** — View your overall progress, streaks, and pillar balance
5. **Weekly Chart** — See your activity for the past 7 days
6. **Growth Chart** — Watch your compound score curve
7. **Recommendations** — Get suggestions on what to focus on next
8. **Skill Gaps** — Identify your weakest pillar

## Project Structure

```
skillforge.py          # Main CLI entry point
models/
  entry.py             # Learning entry data model
  skill.py             # Skill data model with compounding
tracker/
  consume.py           # Pillar 1: knowledge consumption
  build.py             # Pillar 2: skill building
  leverage.py          # Pillar 3: value creation
engine/
  compound.py          # Compounding score calculator
  recommend.py         # Recommendation engine
display/
  dashboard.py         # Terminal dashboard
  charts.py            # ASCII progress charts
storage/
  json_store.py        # JSON file persistence
data/
  skills.json          # Your data (created at runtime)
```

## Philosophy

See [PHILOSOPHY.md](PHILOSOPHY.md) for the full manifesto.

**Learn relentlessly. Build endlessly. Earn indefinitely.**
