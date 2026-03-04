"use client";

import { useEffect, useRef, useState } from "react";
import PageHeader from "../../components/PageHeader";

const STORAGE_KEY = "foundation.decision-terrain";

const createDecision = (id) => ({
  id,
  name: "",
  options: "",
  tradeoffs: "",
  unknowns: "",
});

const sanitizeDecisions = (decisions) => {
  if (!Array.isArray(decisions) || decisions.length === 0) {
    return [createDecision("decision-1")];
  }

  return decisions.map((decision, index) => ({
    id:
      typeof decision?.id === "string" && decision.id.trim()
        ? decision.id
        : `decision-${index + 1}`,
    name: typeof decision?.name === "string" ? decision.name : "",
    options: typeof decision?.options === "string" ? decision.options : "",
    tradeoffs:
      typeof decision?.tradeoffs === "string" ? decision.tradeoffs : "",
    unknowns: typeof decision?.unknowns === "string" ? decision.unknowns : "",
  }));
};

const getNextNumericId = (decisions) => {
  const maxId = decisions.reduce((max, decision) => {
    const match = /^decision-(\d+)$/.exec(decision.id || "");
    if (!match) return max;
    return Math.max(max, Number(match[1]));
  }, 0);

  return maxId + 1;
};

export default function DecisionTerrainPage() {
  const [decisions, setDecisions] = useState([]);
  const [isLoaded, setIsLoaded] = useState(false);
  const nextDecisionId = useRef(1);

  useEffect(() => {
    try {
      const stored = localStorage.getItem(STORAGE_KEY);
      if (stored) {
        const parsed = JSON.parse(stored);
        const normalized = sanitizeDecisions(parsed.decisions);
        setDecisions(normalized);
        nextDecisionId.current = getNextNumericId(normalized);
      } else {
        const defaults = sanitizeDecisions([]);
        setDecisions(defaults);
        nextDecisionId.current = getNextNumericId(defaults);
      }
    } catch {
      const defaults = sanitizeDecisions([]);
      setDecisions(defaults);
      nextDecisionId.current = getNextNumericId(defaults);
    } finally {
      setIsLoaded(true);
    }
  }, []);

  useEffect(() => {
    if (!isLoaded) return;
    localStorage.setItem(STORAGE_KEY, JSON.stringify({ decisions }));
  }, [decisions, isLoaded]);

  const updateDecision = (id, field, value) => {
    setDecisions((prev) =>
      prev.map((decision) =>
        decision.id === id ? { ...decision, [field]: value } : decision
      )
    );
  };

  const addDecision = () => {
    setDecisions((prev) => {
      const newDecision = createDecision(`decision-${nextDecisionId.current}`);
      nextDecisionId.current += 1;
      return [...prev, newDecision];
    });
  };

  const removeDecision = (id) => {
    setDecisions((prev) => {
      if (prev.length <= 1) return prev;
      return prev.filter((decision) => decision.id !== id);
    });
  };

  return (
    <section>
      <PageHeader
        title="Page 3 — Decision Terrain"
        description="Record decision areas, possible options, and uncertainty."
      />

      <div className="toolbar">
        <p>Document choices without automating the final decision.</p>
        <button type="button" className="button" onClick={addDecision}>
          Add Decision
        </button>
      </div>

      <div className="stack">
        {decisions.map((decision, index) => (
          <div className="card" key={decision.id}>
            <div className="card-title-row">
              <h3>Decision {index + 1}</h3>
              <button
                type="button"
                className="button button-ghost"
                onClick={() => removeDecision(decision.id)}
                disabled={decisions.length <= 1}
              >
                Remove
              </button>
            </div>

            <label htmlFor={`decision-name-${decision.id}`}>Decision name</label>
            <input
              id={`decision-name-${decision.id}`}
              type="text"
              value={decision.name}
              onChange={(e) =>
                updateDecision(decision.id, "name", e.target.value)
              }
              placeholder="Example: Choose rollout strategy"
            />

            <label htmlFor={`decision-options-${decision.id}`}>Options</label>
            <textarea
              id={`decision-options-${decision.id}`}
              rows={3}
              value={decision.options}
              onChange={(e) =>
                updateDecision(decision.id, "options", e.target.value)
              }
              placeholder="List options (one per line is fine)"
            />

            <label htmlFor={`decision-tradeoffs-${decision.id}`}>Tradeoffs</label>
            <textarea
              id={`decision-tradeoffs-${decision.id}`}
              rows={3}
              value={decision.tradeoffs}
              onChange={(e) =>
                updateDecision(decision.id, "tradeoffs", e.target.value)
              }
              placeholder="What does each option gain or give up?"
            />

            <label htmlFor={`decision-unknowns-${decision.id}`}>Unknowns</label>
            <textarea
              id={`decision-unknowns-${decision.id}`}
              rows={3}
              value={decision.unknowns}
              onChange={(e) =>
                updateDecision(decision.id, "unknowns", e.target.value)
              }
              placeholder="What is still uncertain?"
            />
          </div>
        ))}
      </div>
    </section>
  );
}
