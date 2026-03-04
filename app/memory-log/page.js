"use client";

import { useEffect, useMemo, useState } from "react";
import PageHeader from "../../components/PageHeader";

const STORAGE_KEY = "foundation.memory-log";

const emptyEntry = {
  date: "",
  summary: "",
  insights: "",
  nextStep: "",
};

const createStoredEntry = (entry) => ({
  id: `log-${Date.now()}-${Math.random().toString(16).slice(2)}`,
  ...entry,
  createdAt: new Date().toISOString(),
});

export default function MemoryLogPage() {
  const [draft, setDraft] = useState(emptyEntry);
  const [entries, setEntries] = useState([]);
  const [isLoaded, setIsLoaded] = useState(false);

  useEffect(() => {
    try {
      const stored = localStorage.getItem(STORAGE_KEY);
      if (stored) {
        const parsed = JSON.parse(stored);
        if (Array.isArray(parsed.entries)) {
          setEntries(parsed.entries);
        }
      }
    } catch {
      setEntries([]);
    } finally {
      setIsLoaded(true);
    }
  }, []);

  useEffect(() => {
    if (!isLoaded) return;
    localStorage.setItem(STORAGE_KEY, JSON.stringify({ entries }));
  }, [entries, isLoaded]);

  const sortedEntries = useMemo(
    () =>
      [...entries].sort((a, b) => {
        if (a.date === b.date) {
          return b.createdAt.localeCompare(a.createdAt);
        }
        return b.date.localeCompare(a.date);
      }),
    [entries]
  );

  const updateDraft = (field, value) => {
    setDraft((prev) => ({ ...prev, [field]: value }));
  };

  const addEntry = (event) => {
    event.preventDefault();
    if (!draft.date || !draft.summary.trim()) {
      return;
    }

    setEntries((prev) => [createStoredEntry(draft), ...prev]);
    setDraft(emptyEntry);
  };

  const removeEntry = (id) => {
    setEntries((prev) => prev.filter((entry) => entry.id !== id));
  };

  return (
    <section>
      <PageHeader
        title="Page 4 — Memory Log"
        description="Capture each session to preserve context and progress."
      />

      <form className="card" onSubmit={addEntry}>
        <label htmlFor="log-date">Date</label>
        <input
          id="log-date"
          type="date"
          value={draft.date}
          onChange={(e) => updateDraft("date", e.target.value)}
          required
        />

        <label htmlFor="log-summary">Session summary</label>
        <textarea
          id="log-summary"
          rows={3}
          value={draft.summary}
          onChange={(e) => updateDraft("summary", e.target.value)}
          placeholder="What did this session focus on?"
          required
        />

        <label htmlFor="log-insights">Key insights</label>
        <textarea
          id="log-insights"
          rows={3}
          value={draft.insights}
          onChange={(e) => updateDraft("insights", e.target.value)}
          placeholder="What became clearer?"
        />

        <label htmlFor="log-next-step">Next step</label>
        <textarea
          id="log-next-step"
          rows={2}
          value={draft.nextStep}
          onChange={(e) => updateDraft("nextStep", e.target.value)}
          placeholder="What should happen next?"
        />

        <div className="form-actions">
          <button type="submit" className="button">
            Add to Log
          </button>
        </div>
      </form>

      <section className="stack">
        {sortedEntries.length === 0 ? (
          <div className="card muted">
            <p>No sessions recorded yet.</p>
          </div>
        ) : (
          sortedEntries.map((entry) => (
            <article key={entry.id} className="card">
              <div className="card-title-row">
                <h3>{entry.date}</h3>
                <button
                  type="button"
                  className="button button-ghost"
                  onClick={() => removeEntry(entry.id)}
                >
                  Delete
                </button>
              </div>
              <p>
                <strong>Session summary:</strong> {entry.summary}
              </p>
              <p>
                <strong>Key insights:</strong> {entry.insights || "—"}
              </p>
              <p>
                <strong>Next step:</strong> {entry.nextStep || "—"}
              </p>
            </article>
          ))
        )}
      </section>
    </section>
  );
}
