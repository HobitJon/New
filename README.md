# Foundation Suite — Problem Definition System (Prototype)

This is the first local prototype of the **Foundation Suite**, built as a simple web app.

It is designed to support human thinking, not automate decisions.

## Design principles in this prototype

1. The system does **not** make decisions for the user.
2. The app helps clarify problems and map decision terrain.
3. The human remains the final validator of all outputs.
4. The interface is simple and readable for non-programmers.

---

## Stack

- **Next.js** (App Router)
- **React**
- Plain CSS (no heavy UI framework)
- Browser **localStorage** for local-only session data

---

## Pages included

### Page 1 — Problem Definition (`/`)

Fields:
- Problem Title
- Why this problem matters
- Current situation
- Desired outcome
- Constraints
- What is out of scope

### Page 2 — Decomposition Plan (`/decomposition-plan`)

Break the problem into **3–7 units**.

Per unit:
- Unit name
- Question this unit answers
- Dependency (what must happen before it)

### Page 3 — Decision Terrain (`/decision-terrain`)

Record decisions with:
- Decision name
- Options
- Tradeoffs
- Unknowns

### Page 4 — Memory Log (`/memory-log`)

Running session log with:
- Date
- Session summary
- Key insights
- Next step

---

## Project structure

```text
foundation-suite/
├─ app/
│  ├─ decomposition-plan/
│  │  └─ page.js
│  ├─ decision-terrain/
│  │  └─ page.js
│  ├─ memory-log/
│  │  └─ page.js
│  ├─ globals.css
│  ├─ layout.js
│  └─ page.js
├─ components/
│  ├─ AppNav.js
│  └─ PageHeader.js
├─ .gitignore
├─ eslint.config.mjs
├─ next.config.mjs
├─ package-lock.json
├─ package.json
└─ README.md
```

---

## How to run locally (step-by-step)

### 1) Go to the project folder

```bash
cd /workspace
```

### 2) Install dependencies

```bash
npm install
```

### 3) Start the development server

```bash
npm run dev
```

### 4) Open in browser

Visit:

```text
http://localhost:3000
```

### 5) Build for production (optional check)

```bash
npm run build
npm run start
```

---

## Notes

- All data is saved in your browser via localStorage.
- This prototype has no backend and no external database.
- The app helps structure thinking, but the final decisions are always human-owned.
