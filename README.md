# MatSci Copilot

**An agentic AI platform for accelerating materials discovery.**

---

## Vision

The pace of materials discovery has been a bottleneck in some of the most consequential scientific challenges of our time — from next-generation battery electrodes and solar cell absorbers to hydrogen storage materials and thermoelectrics. Historically, identifying a promising new material requires years of trial-and-error synthesis, costly DFT simulations, and manually sifting through fragmented literature spread across thousands of papers and databases.

MatSci Copilot is built on the premise that this bottleneck can be broken.

By combining large language models with structured materials databases, retrieval-augmented generation over scientific literature, and machine learning property predictors, MatSci Copilot lets researchers query the materials space in plain language and receive grounded, data-backed answers in seconds — not weeks. Ask it to find stable oxide semiconductors with a band gap suitable for photovoltaics, and it will search the Materials Project, retrieve relevant literature context, run ML property predictions, rank candidates by thermodynamic stability, and explain the tradeoffs — all in a single query.

The longer-term ambition is to act as a co-pilot throughout the full discovery pipeline: hypothesis generation, candidate screening, structure analysis, experiment planning, and report generation. Not a replacement for domain expertise, but a force multiplier for it — one that makes the collective knowledge of materials science queryable, composable, and actionable.

---

## What It Does

- **Natural language materials search** — query the Materials Project database by composition, band gap, formation energy, stability, and crystal system using plain English
- **RAG-grounded answers** — responses are grounded in ingested materials science literature with cited sources, not hallucinated from training data
- **ML property prediction** — predict band gap and formation energy for arbitrary compositions using matminer-featurized models, with confidence estimates and feature importances
- **Agentic orchestration** — a LangGraph pipeline dynamically routes each query to the right combination of tools, chains multi-step reasoning, and synthesizes results into a coherent answer
- **Full tool trace** — see exactly which tools were called, in what order, and why

---

## Architecture

```
React + TypeScript + Vite + Tailwind
        │
        │ HTTP
        ▼
FastAPI + Pydantic
        │
        │ LangGraph
        ▼
Agentic Pipeline
  classify_query → [RAG | Materials Project | pymatgen | ML Predictor] → generate_answer
        │
   ┌────┴──────────────┐
Chroma (vector store)  SQLite (materials cache)   scikit-learn / XGBoost
```

**Tech stack:** React · TypeScript · Vite · Tailwind CSS · FastAPI · LangChain · LangGraph · LangSmith · Chroma · pymatgen · matminer · scikit-learn · XGBoost · SQLite · Docker

---

## Running the App

### Prerequisites

- Docker and Docker Compose, **or** Python 3.10+ and Node.js 18+
- API keys: Anthropic, Materials Project, and optionally LangSmith (for tracing)

### Setup

Copy the environment file and fill in your keys:

```bash
cp .env.example .env
# edit .env with your API keys
```

### Option 1 — Docker (recommended)

```bash
docker-compose up --build
```

- Frontend: http://localhost:3000
- Backend: http://localhost:8000

### Option 2 — Local dev

**Backend:**

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

**Frontend** (in a separate terminal):

```bash
cd frontend
npm install
npm run dev
```

- Frontend dev server: http://localhost:5173
- Backend API: http://localhost:8000

---

## Example Queries

- *"Find stable oxide semiconductors with band gap between 1 and 3 eV"*
- *"What is energy above hull and why does it matter for stability?"*
- *"Predict the band gap of LiFePO4 and explain which features drive it"*
- *"Compare Li-Fe-O and Li-Mn-O candidates for cathode applications"*

---

## Project Status

Currently in active development. See [`DESIGN.md`](DESIGN.md) for the full architecture, implementation phases, and evaluation plan.

| Phase | Status |
|-------|--------|
| 0 — Full-stack scaffold | Complete |
| 1 — RAG over literature | In progress |
| 2 — Materials Project API | Planned |
| 3 — ML property predictor | Planned |
| 4 — LangGraph orchestration | Planned |
| 5 — Evaluation + reliability | Planned |
| 6 — Deployment + polish | Planned |
