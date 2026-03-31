# SkillForge User Manual

*Your companion guide to building skills that compound.*

---

## Table of Contents

1. [Getting Started](#getting-started)
2. [Your First Session](#your-first-session)
3. [The Three Pillars](#the-three-pillars)
   - [Pillar 1: Log Learning (Consume)](#pillar-1-log-learning-consume)
   - [Pillar 2: Log Building (Build)](#pillar-2-log-building-build)
   - [Pillar 3: Log Leverage (Value)](#pillar-3-log-leverage-value)
4. [Dashboard](#dashboard)
5. [Charts](#charts)
   - [Weekly Chart](#weekly-chart)
   - [Growth Chart](#growth-chart)
6. [Recommendations](#recommendations)
7. [Skill Gap Analysis](#skill-gap-analysis)
8. [Understanding Your Scores](#understanding-your-scores)
   - [How Compound Scoring Works](#how-compound-scoring-works)
   - [Pillar Multipliers](#pillar-multipliers)
   - [Streaks](#streaks)
   - [Levels](#levels)
9. [Your Data](#your-data)
10. [Daily Workflow](#daily-workflow)
11. [Tips for Getting the Most Out of SkillForge](#tips-for-getting-the-most-out-of-skillforge)
12. [Troubleshooting](#troubleshooting)

---

## Getting Started

### Prerequisites

- Python 3.8 or higher installed on your machine
- A terminal (Command Prompt, PowerShell, Terminal, or any shell)

### Installation

Open your terminal and navigate to the SkillForge folder:

```bash
cd /path/to/New
```

Install the required packages:

```bash
pip install -r requirements.txt
```

That's it. You're ready.

### Launching SkillForge

```bash
python skillforge.py
```

You'll see the welcome screen:

```
 SKILLFORGE
 Relentless Skill. Infinite Leverage.
 I build skills that pay forever.

Welcome! Start your skill-building journey.
```

---

## Your First Session

Here's a guided walkthrough for your very first time using SkillForge. Follow along step by step.

### Step 1: Log your first learning session

Type `1` and press Enter.

```
Choose [1-9]: 1

--- Log Knowledge Consumption ---
What did you study? (book, course, article, video, etc.)

Skill name: Python
What did you study? Read chapter 1 of Automate the Boring Stuff
Time spent (minutes): 30
Tags (comma-separated, or press Enter to skip): python, book, basics
```

You'll see:

```
Knowledge logged. Skill compounds.
  Python: 0.5h total | Score: 30.2
```

Your first entry is saved. The journey has begun.

### Step 2: Log something you built

Type `2` and press Enter.

```
Choose [1-9]: 2

--- Log Skill Building ---
What did you build or practice?

Skill name: Python
What did you build/practice? Wrote a script that renames files in a folder
Time spent (minutes): 45
Difficulty (1-5): 3
Tags (comma-separated, or press Enter to skip): python, scripting, automation
```

You'll see:

```
Build logged. Apply what you learn.
  Python: 1 builds | 1.2h total | Score: 98.1
```

Notice the score jumped significantly — building scores 1.5x more than consuming.

### Step 3: Check your dashboard

Type `4` and press Enter. You'll see a full overview:

```
───────────── SKILLFORGE DASHBOARD ─────────────

╭──────────── Overview ────────────╮
│ Compound Score: 98               │
│ Level: Novice                    │
│ Longest Streak: 1 day            │
│ Total Skills: 1                  │
╰──────────────────────────────────╯

         Pillar Balance
┏━━━━━━━━━━┳━━━━━━━┳━━━━━━━━━━━━━┳━━━━━┓
┃ Pillar   ┃ Hours ┃ Balance     ┃   % ┃
┡━━━━━━━━━━╇━━━━━━━╇━━━━━━━━━━━━━╇━━━━━┩
│ Consume  │   0.5 │ ############│  40%│
│ Build    │   0.8 │ ############│  60%│
│ Leverage │   0.0 │             │   0%│
└──────────┴───────┴─────────────┴─────┘
```

### Step 4: Get recommendations

Type `7` and press Enter.

```
Recommendations:
  > [Python] You've built skills but haven't created value yet.
    Look for opportunities to leverage!
```

SkillForge is nudging you toward Pillar 3: turn what you know into real-world value.

### Step 5: Exit

Type `9` to save and quit. Your data is automatically backed up.

```
Keep compounding. Skill pays forever.
```

Next time you run `python skillforge.py`, everything is right where you left it.

---

## The Three Pillars

SkillForge tracks your growth across three pillars. Each one represents a stage in the journey from knowledge to freedom.

```
Consume → Build → Leverage
(learn)   (apply)  (earn)
```

### Pillar 1: Log Learning (Consume)

**Menu option:** `1`

This is where every skill begins. Log what you study, read, watch, or research.

**Prompts you'll see:**

| Prompt | What to enter | Example |
|--------|--------------|---------|
| Skill name | The skill you're developing | `Python` |
| What did you study? | Brief description of what you consumed | `Watched YouTube tutorial on APIs` |
| Time spent (minutes) | How long you spent, in minutes | `30` |
| Tags | Optional comma-separated labels | `python, api, tutorial` |

**Score multiplier:** 1.0x (base rate)

**When to use this:**
- Reading a book or article
- Watching a tutorial or course
- Researching a topic
- Attending a lecture or workshop
- Listening to a podcast about a skill

---

### Pillar 2: Log Building (Build)

**Menu option:** `2`

This is where knowledge becomes skill. Log what you practice, create, or experiment with.

**Prompts you'll see:**

| Prompt | What to enter | Example |
|--------|--------------|---------|
| Skill name | The skill you're building | `Python` |
| What did you build/practice? | What you created or worked on | `Built a to-do list CLI app` |
| Time spent (minutes) | How long you spent | `60` |
| Difficulty (1-5) | How challenging it was | `4` |
| Tags | Optional labels | `python, project, cli` |

**Score multiplier:** 1.5x (50% bonus over consuming)

**The difficulty rating (1-5):**

| Rating | Meaning | Example |
|--------|---------|---------|
| 1 | Very easy, routine practice | Copying a tutorial step by step |
| 2 | Slightly challenging | Modifying tutorial code on your own |
| 3 | Moderate, required some problem-solving | Building something with guidance |
| 4 | Hard, significant problem-solving | Building something from scratch |
| 5 | Very hard, pushed your limits | Solving a problem with no clear path |

**When to use this:**
- Writing code from scratch
- Building a project or feature
- Solving coding challenges
- Practicing a technique repeatedly
- Experimenting with a new tool or framework

---

### Pillar 3: Log Leverage (Value)

**Menu option:** `3`

This is where skill becomes freedom. Log real-world value you created from your abilities.

**Prompts you'll see:**

| Prompt | What to enter | Example |
|--------|--------------|---------|
| Skill used | Which skill you leveraged | `Python` |
| Type | One of: `income`, `opportunity`, `project`, `other` | `income` |
| Describe the value created | What you delivered | `Automated report generation for a client` |
| Amount earned ($) | Dollar amount (only if type is `income`) | `500` |
| Time spent (minutes) | How long the work took | `120` |

**Score multiplier:** 2.0x (double the base rate)

**Value types explained:**

| Type | What it means | Example |
|------|--------------|---------|
| `income` | You earned money directly | Freelance work, sold a product |
| `opportunity` | A door opened because of your skill | Got a job interview, speaking invite |
| `project` | You delivered something real | Launched an app, completed a client project |
| `other` | Any other form of value | Taught someone, contributed to open source |

**When to use this:**
- Completing freelance or contract work
- Landing a job or interview because of a skill
- Shipping a product or feature
- Teaching or mentoring others
- Any moment a skill directly created value

---

## Dashboard

**Menu option:** `4`

The dashboard is your command center. It shows everything at a glance:

- **Compound Score** — Your total compounding score across all skills
- **Level** — Your current rank (Novice through Grandmaster)
- **Longest Streak** — Most consecutive days with at least one log
- **Total Skills** — How many skills you're tracking
- **Pillar Balance** — Visual bar chart showing your % split across Consume/Build/Leverage
- **Top Skills** — Your highest-scoring skills ranked by compound score
- **Today's Activity** — Everything you've logged today
- **Nudges** — Smart alerts when your pillars are imbalanced
- **Quote** — A random motivational line from the philosophy

---

## Charts

### Weekly Chart

**Menu option:** `5`

Shows your activity for one skill over the last 7 days as a bar chart.

```
        Weekly Activity: Python
┏━━━━━┳━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Day ┃ Minutes ┃ Chart                  ┃
┡━━━━━╇━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━┩
│ Mon │      30 │ ###########            │
│ Tue │      45 │ ################       │
│ Wed │      60 │ ######################│
│ Thu │       0 │                        │
│ Fri │      20 │ #######                │
│ Sat │      90 │ ##############################│
│ Sun │      15 │ #####                  │
└─────┴─────────┴────────────────────────┘
```

After selecting this option, you'll be asked to choose which skill to chart.

### Growth Chart

**Menu option:** `6`

Shows how your compound score for a skill has grown over time. The curve gets steeper the more consistently you practice — that's compounding in action.

After selecting this option, you'll be asked to choose which skill to chart. You need at least 2 entries on different dates to see meaningful data.

---

## Recommendations

**Menu option:** `7`

SkillForge analyzes your entries and gives you actionable suggestions. It detects:

| Pattern | Recommendation |
|---------|---------------|
| Lots of consuming, no building | "You've studied but never practiced. Time to build something!" |
| 3x more consuming than building | "Heavy on theory. Try applying what you've learned." |
| Building but never leveraging | "You've built skills but haven't created value yet." |
| No activity for 3-6 days | "Stay consistent!" |
| No activity for 7+ days | "Don't break the chain!" |
| Everything balanced | "You're on track! Keep stacking skills daily." |

---

## Skill Gap Analysis

**Menu option:** `8`

Tells you which of the three pillars you've spent the least time on, so you know where to focus:

```
Skill Gap Analysis:
  Your weakest pillar is: Value Creation (income, opportunities, deliverables).
  Focus here to balance your growth.
```

---

## Understanding Your Scores

### How Compound Scoring Works

Your score isn't just total time. It uses a real compounding formula:

```
Compound Score = Base Score x (1.05) ^ Streak Weeks
```

- **Base Score** = Sum of all entry scores (minutes x pillar multiplier)
- **1.05** = 5% weekly compounding rate
- **Streak Weeks** = Your current consecutive-day streak divided by 7

This means:
- 1 week streak = 5% bonus
- 4 week streak = 21.6% bonus
- 12 week streak = 79.6% bonus
- 1 year streak = 1,164% bonus (12.6x multiplier!)

**The message is clear: consistency is everything.**

### Pillar Multipliers

Not all time is scored equally. Applied knowledge is worth more than theory.

| Pillar | Multiplier | 60 minutes = |
|--------|-----------|-------------|
| Consume | 1.0x | 60 points |
| Build | 1.5x | 90 points |
| Leverage | 2.0x | 120 points |

### Streaks

A streak counts consecutive days where you logged at least one entry for a skill. Your streak resets if you miss a full day (yesterday and today both have no entries).

- Log something every day to keep your streak alive
- Even 10 minutes counts — consistency beats intensity
- Your streak directly multiplies your compound score

### Levels

Your level is based on your total compound score across all skills:

| Score | Level |
|-------|-------|
| 0+ | Novice |
| 100+ | Apprentice |
| 500+ | Practitioner |
| 2,000+ | Expert |
| 10,000+ | Master |
| 50,000+ | Grandmaster |

---

## Your Data

All your data lives in one file:

```
data/skills.json
```

- It's a plain JSON file you can open in any text editor
- It's created automatically when you log your first entry
- A timestamped backup is saved every time you exit (e.g., `skills_backup_20260331_143022.json`)
- The `data/` folder is gitignored — your personal data stays private

### Data safety

- Your data never leaves your machine
- Backups are automatic on every exit
- You can copy `skills.json` to move your data anywhere

---

## Daily Workflow

Here's a recommended daily routine with SkillForge:

### Morning (2 minutes)
1. Run `python skillforge.py`
2. Check your **Dashboard** (`4`) to see your streak and score
3. Check **Recommendations** (`7`) to know what to focus on today

### Throughout the day
4. After each study session, log it with **Log Learning** (`1`)
5. After building or practicing, log it with **Log Building** (`2`)
6. After creating value, log it with **Log Leverage** (`3`)

### Evening (1 minute)
7. Check your **Dashboard** (`4`) one more time to see today's progress
8. Exit with `9` — auto-backup saves your data

### Weekly review
- Check your **Weekly Chart** (`5`) for each active skill
- Check **Skill Gaps** (`8`) to see which pillar needs attention
- Check your **Growth Chart** (`6`) to see the compounding curve

---

## Tips for Getting the Most Out of SkillForge

### 1. Log immediately, not later
The best time to log is right after you finish. Don't wait until end of day — you'll forget details and undercount your time.

### 2. Be specific in descriptions
Instead of "studied Python", write "Read chapter on decorators and practiced 3 examples." Future you will thank present you.

### 3. Use tags consistently
Pick a tagging system and stick with it. Good examples:
- Skill categories: `python, web, data, ai`
- Activity types: `book, tutorial, course, project`
- Projects: `skillforge, portfolio, freelance`

### 4. Don't skip easy days
A 10-minute session keeps your streak alive and your score compounding. Missing one day resets the multiplier. Small consistent effort beats large sporadic effort.

### 5. Push toward Leverage
It's natural to stay in Consume mode forever. The app will nudge you, but actively look for ways to move from Consume → Build → Leverage. That's where the real growth happens.

### 6. Track multiple skills
Don't limit yourself to one skill. The philosophy says "don't depend on one path." Track everything you're actively developing.

### 7. Review weekly, not daily
The dashboard is motivating daily, but the real insights come from weekly patterns. Use the charts and gap analysis on weekends to plan the next week.

---

## Troubleshooting

### "No module named 'rich'" or similar import error
Run the install command again:
```bash
pip install -r requirements.txt
```

### "No skills tracked yet" when selecting charts
You need to log at least one entry before charts and skill selection work. Start with option `1`, `2`, or `3`.

### "Not enough data for growth chart"
The growth chart needs entries on at least 2 different dates. Keep logging and check back tomorrow.

### Data seems lost after restarting
Make sure you're running `python skillforge.py` from the same directory (the one containing the `data/` folder). Your data lives in `data/skills.json`.

### Want to start fresh
Delete the data file and start over:
```bash
rm data/skills.json
```

### Want to restore from backup
Check the `data/` folder for backup files (named `skills_backup_YYYYMMDD_HHMMSS.json`), then copy one back:
```bash
cp data/skills_backup_20260331_143022.json data/skills.json
```

---

## What's Next?

SkillForge grows as you grow. Future possibilities:

- **Web dashboard** — View your progress in a browser with Flask or Streamlit
- **GitHub integration** — Auto-log your commits as Build entries
- **AI recommendations** — Smarter suggestions using language models
- **Data export** — CSV/PDF reports of your growth journey
- **Mobile access** — Track on the go

But for now, the most important next step is simple:

**Open your terminal. Run SkillForge. Log your first session.**

---

*I don't dabble. I commit.*

*Learn relentlessly. Build endlessly. Earn indefinitely.*
