"use client";

import { useEffect, useRef, useState } from "react";
import PageHeader from "../../components/PageHeader";

const STORAGE_KEY = "foundation.decomposition-plan";
const MIN_UNITS = 3;
const MAX_UNITS = 7;

const createUnit = (id) => ({
  id,
  name: "",
  question: "",
  dependency: "",
});

const sanitizeUnits = (units) => {
  const safeUnits = Array.isArray(units) ? units.slice(0, MAX_UNITS) : [];

  const sanitized = safeUnits.map((unit, index) => ({
    id:
      typeof unit?.id === "string" && unit.id.trim()
        ? unit.id
        : `unit-${index + 1}`,
    name: typeof unit?.name === "string" ? unit.name : "",
    question: typeof unit?.question === "string" ? unit.question : "",
    dependency: typeof unit?.dependency === "string" ? unit.dependency : "",
  }));

  while (sanitized.length < MIN_UNITS) {
    sanitized.push(createUnit(`unit-${sanitized.length + 1}`));
  }

  return sanitized;
};

const getNextNumericId = (units) => {
  const maxId = units.reduce((max, unit) => {
    const match = /^unit-(\d+)$/.exec(unit.id || "");
    if (!match) return max;
    return Math.max(max, Number(match[1]));
  }, 0);

  return maxId + 1;
};

export default function DecompositionPlanPage() {
  const [units, setUnits] = useState([]);
  const [isLoaded, setIsLoaded] = useState(false);
  const nextUnitId = useRef(1);

  useEffect(() => {
    try {
      const stored = localStorage.getItem(STORAGE_KEY);
      if (stored) {
        const parsed = JSON.parse(stored);
        const normalized = sanitizeUnits(parsed.units);
        setUnits(normalized);
        nextUnitId.current = getNextNumericId(normalized);
      } else {
        const defaults = sanitizeUnits([]);
        setUnits(defaults);
        nextUnitId.current = getNextNumericId(defaults);
      }
    } catch {
      const defaults = sanitizeUnits([]);
      setUnits(defaults);
      nextUnitId.current = getNextNumericId(defaults);
    } finally {
      setIsLoaded(true);
    }
  }, []);

  useEffect(() => {
    if (!isLoaded) return;
    localStorage.setItem(STORAGE_KEY, JSON.stringify({ units }));
  }, [units, isLoaded]);

  const updateUnit = (id, field, value) => {
    setUnits((prev) =>
      prev.map((unit) => (unit.id === id ? { ...unit, [field]: value } : unit))
    );
  };

  const addUnit = () => {
    setUnits((prev) => {
      if (prev.length >= MAX_UNITS) return prev;
      const newUnit = createUnit(`unit-${nextUnitId.current}`);
      nextUnitId.current += 1;
      return [...prev, newUnit];
    });
  };

  const removeUnit = (id) => {
    setUnits((prev) => {
      if (prev.length <= MIN_UNITS) return prev;
      return prev.filter((unit) => unit.id !== id);
    });
  };

  return (
    <section>
      <PageHeader
        title="Page 2 — Decomposition Plan"
        description="Break the problem into manageable units (3 to 7)."
      />

      <div className="toolbar">
        <p>
          Units: {units.length} / {MAX_UNITS}
        </p>
        <button
          type="button"
          className="button"
          onClick={addUnit}
          disabled={units.length >= MAX_UNITS}
        >
          Add Unit
        </button>
      </div>

      <div className="stack">
        {units.map((unit, index) => (
          <div className="card" key={unit.id}>
            <div className="card-title-row">
              <h3>Unit {index + 1}</h3>
              <button
                type="button"
                className="button button-ghost"
                onClick={() => removeUnit(unit.id)}
                disabled={units.length <= MIN_UNITS}
              >
                Remove
              </button>
            </div>

            <label htmlFor={`unit-name-${unit.id}`}>Unit name</label>
            <input
              id={`unit-name-${unit.id}`}
              type="text"
              value={unit.name}
              onChange={(e) => updateUnit(unit.id, "name", e.target.value)}
              placeholder="Example: Stakeholder alignment"
            />

            <label htmlFor={`unit-question-${unit.id}`}>
              Question this unit answers
            </label>
            <textarea
              id={`unit-question-${unit.id}`}
              rows={3}
              value={unit.question}
              onChange={(e) => updateUnit(unit.id, "question", e.target.value)}
              placeholder="What specific question will this unit clarify?"
            />

            <label htmlFor={`unit-dependency-${unit.id}`}>
              Dependency (what must happen before it)
            </label>
            <input
              id={`unit-dependency-${unit.id}`}
              type="text"
              value={unit.dependency}
              onChange={(e) =>
                updateUnit(unit.id, "dependency", e.target.value)
              }
              placeholder="Example: Complete customer interviews first"
            />
          </div>
        ))}
      </div>
    </section>
  );
}
