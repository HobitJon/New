"use client";

import { useEffect, useState } from "react";
import PageHeader from "../components/PageHeader";

const STORAGE_KEY = "foundation.problem-definition";

const initialProblem = {
  problemTitle: "",
  whyItMatters: "",
  currentSituation: "",
  desiredOutcome: "",
  constraints: "",
  outOfScope: "",
};

export default function ProblemDefinitionPage() {
  const [problem, setProblem] = useState(initialProblem);
  const [isLoaded, setIsLoaded] = useState(false);

  useEffect(() => {
    try {
      const stored = localStorage.getItem(STORAGE_KEY);

      if (stored) {
        setProblem({ ...initialProblem, ...JSON.parse(stored) });
      }
    } catch {
      setProblem(initialProblem);
    } finally {
      setIsLoaded(true);
    }
  }, []);

  useEffect(() => {
    if (!isLoaded) return;
    localStorage.setItem(STORAGE_KEY, JSON.stringify(problem));
  }, [problem, isLoaded]);

  const updateField = (field, value) => {
    setProblem((prev) => ({ ...prev, [field]: value }));
  };

  return (
    <section>
      <PageHeader
        title="Page 1 — Problem Definition"
        description="Define the problem clearly before exploring actions."
      />

      <div className="card">
        <label htmlFor="problemTitle">Problem Title</label>
        <input
          id="problemTitle"
          type="text"
          value={problem.problemTitle}
          onChange={(e) => updateField("problemTitle", e.target.value)}
          placeholder="Name the problem in one line"
        />

        <label htmlFor="whyItMatters">Why this problem matters</label>
        <textarea
          id="whyItMatters"
          rows={4}
          value={problem.whyItMatters}
          onChange={(e) => updateField("whyItMatters", e.target.value)}
          placeholder="Why is this worth solving?"
        />

        <label htmlFor="currentSituation">Current situation</label>
        <textarea
          id="currentSituation"
          rows={4}
          value={problem.currentSituation}
          onChange={(e) => updateField("currentSituation", e.target.value)}
          placeholder="Describe the present state"
        />

        <label htmlFor="desiredOutcome">Desired outcome</label>
        <textarea
          id="desiredOutcome"
          rows={4}
          value={problem.desiredOutcome}
          onChange={(e) => updateField("desiredOutcome", e.target.value)}
          placeholder="What would a better state look like?"
        />

        <label htmlFor="constraints">Constraints</label>
        <textarea
          id="constraints"
          rows={3}
          value={problem.constraints}
          onChange={(e) => updateField("constraints", e.target.value)}
          placeholder="Time, budget, legal, technical, or team constraints"
        />

        <label htmlFor="outOfScope">What is out of scope</label>
        <textarea
          id="outOfScope"
          rows={3}
          value={problem.outOfScope}
          onChange={(e) => updateField("outOfScope", e.target.value)}
          placeholder="What this effort will not try to solve"
        />
      </div>
    </section>
  );
}
