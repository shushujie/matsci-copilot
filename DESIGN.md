# MatSci Copilot — Design Document
## Agentic RAG Web App for Materials Discovery

---

## 1. Project Overview

A full-stack web application where users ask materials science questions in natural language and
receive grounded, data-backed answers. The system combines:

- **Unstructured knowledge** via RAG over scientific documents
- **Structured materials data** via the Materials Project API
- **Domain computation** via pymatgen analysis tools
- **ML prediction** via trained property prediction models
- **Agentic orchestration** via LangGraph with conditional routing

**Example query:** Find stable oxide semiconductor candidates with band gap between 1 and 3 eV
and explain the tradeoffs.

**Expected output:** candidate materials table, Materials Project data, RAG-grounded explanation,
ML predictions with confidence, limitations, and a downloadable report.

**MVP use case:** Stable oxide semiconductor discovery — oxides are broad and familiar,
stability and band gap are easy to explain, and both RAG and structured search apply well.

---

## 2. System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                       CLIENT LAYER                           │
│  React + TypeScript + Vite + Tailwind CSS + shadcn/ui        │
│  ChatPage | MaterialsSearchPage | PredictionPage | Reports   │
└───────────────────────┬─────────────────────────────────────┘
                        │ HTTP / WebSocket
┌───────────────────────▼─────────────────────────────────────┐
│                     BACKEND LAYER                            │
│               FastAPI + Pydantic + SQLite                    │
│        /api/chat  /api/materials/search  /api/predict        │
└───────────────────────┬─────────────────────────────────────┘
                        │ LangChain / LangGraph
┌───────────────────────▼─────────────────────────────────────┐
│                 ORCHESTRATION LAYER                          │
│              LangGraph Agent (pipeline specification)        │
│                                                              │
│  classify_query → [route to tools] → generate_answer        │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌───────────────────┐  │
│  │ RAG Retriever│  │ Mat. Project │  │  pymatgen Tool    │  │
│  │    Tool      │  │  API Tool    │  │  (structure ana.) │  │
│  └──────────────┘  └──────────────┘  └───────────────────┘  │
│  ┌──────────────┐  ┌──────────────┐                          │
│  │  ML Property │  │   Report     │                          │
│  │  Predictor   │  │  Generator   │                          │
│  └──────────────┘  └──────────────┘                          │
└──────┬──────────────────┬──────────────────┬────────────────┘
       │                  │                  │
┌──────▼──────┐  ┌────────▼──────┐  ┌────────▼──────────────┐
│  Vector DB  │  │  Relational   │  │    ML Model Layer      │
│  Chroma     │  │  DB (SQLite)  │  │  scikit-learn/XGBoost  │
│  (RAG docs) │  │  (materials,  │  │  matminer features     │
│             │  │   sessions)   │  │                        │
└─────────────┘  └───────────────┘  └────────────────────────┘
```

---

## 3. Core AI Workflow

```
User Query
    │
    ▼
Query Classifier (LangGraph node)
    │
    ├── General materials question?  →  RAG retrieval
    ├── Needs real material data?    →  Materials Project API tool
    ├── Needs structure/composition? →  pymatgen tool
    ├── Needs property prediction?   →  ML predictor tool
    └── Needs report?                →  Report generator

All tool outputs
    │
    ▼
Grounded Answer Generator
    │
    ▼
Answer + Citations + Candidate Table + Tool Trace + Limitations
```

The orchestration layer **specifies the pipeline** dynamically for each query — which tools
to call, in what order, and how to pass outputs between steps.

---

## 4. Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React, TypeScript, Vite, Tailwind CSS, shadcn/ui, Recharts |
| Backend | Python, FastAPI, Pydantic |
| LLM Orchestration | LangChain, LangGraph, LangSmith |
| Materials Tools | pymatgen, mp-api, matminer |
| ML | scikit-learn, XGBoost, optional PyTorch |
| Vector Store | Chroma (MVP), optional Qdrant or Weaviate later |
| Database | SQLite (MVP), PostgreSQL (production) |
| Deployment | Docker Compose locally, Render / Fly.io / AWS ECS |

---

## 5. LangGraph State

```python
class AgentState(TypedDict):
    user_query: str
    route: list[str]
    retrieved_docs: list[dict]
    materials_results: list[dict]
    prediction_results: list[dict]
    analysis_results: dict
    final_answer: str
    sources: list[dict]
    errors: list[str]
```

**Graph nodes:**
- `classify_query` — routes query to one or more tool paths
- `retrieve_context` — RAG retrieval from Chroma
- `search_materials` — Materials Project API call
- `analyze_structure` — pymatgen computation
- `predict_property` — ML model inference
- `rank_candidates` — sort and filter results
- `generate_answer` — LLM synthesis with grounded context
- `validate_answer` — check citations and limitations present

---

## 6. Tools

### Tool 1: RAG Retriever
- Chroma vector store over ingested materials science documents
- Sources: Materials Project docs, pymatgen docs, Matbench Discovery docs, open-access papers
- Each chunk stores: `source`, `title`, `url`, `section`, `doc_type`
- Returns: retrieved snippets + citations

### Tool 2: Materials Project API Search
- Filters: elements, band gap, formation energy, energy above hull, crystal system, density
- Returns per material: `material_id`, `formula`, `band_gap`, `formation_energy_per_atom`,
  `energy_above_hull`, `crystal_system`, structure summary
- Results cached in SQLite to reduce latency

### Tool 3: pymatgen Analysis
- Parse formulas, reduced formulas, element fractions
- Guess oxidation states, summarize crystal structures
- Deterministic — grounds domain reasoning in real computation

### Tool 4: ML Property Predictor
- Trained on matminer-featurized compositions
- Target: band gap or formation energy (RandomForest / XGBoost baseline)
- Returns: predicted value, MAE/RMSE/R², confidence level, top feature importances

### Tool 5: Report Generator
- Assembles answer, candidate table, citations, and limitations into markdown
- Exportable as PDF-style report

---

## 7. API Design

```
POST /api/chat
  Request:  { "message": "..." }
  Response: {
    "answer": "...",
    "candidates": [{ "formula", "material_id", "band_gap", "energy_above_hull" }],
    "sources": [{ "title", "url", "chunk_id" }],
    "tools_called": ["materials_project_search", "rag_retriever"],
    "limitations": ["..."]
  }

POST /api/materials/search
POST /api/predict
POST /api/report
```

---

## 8. Database Schema

**materials table**
```
id, material_id, formula, elements, band_gap,
formation_energy_per_atom, energy_above_hull,
crystal_system, source, created_at
```

**queries table**
```
id, user_query, agent_route, tools_called,
answer, latency_ms, created_at
```

---

## 9. Prompt Design

**System prompt (answer generation):**
```
You are a materials science AI assistant.
Ground answers in retrieved context or tool results only.
Label predicted values as predictions. Label database values as database values.
Never claim a material is experimentally validated unless the source says so.
Always include limitations.
```

**Router prompt:**
```
Classify the user request into one or more categories:
1. RAG_QA
2. MATERIALS_SEARCH
3. STRUCTURE_ANALYSIS
4. PROPERTY_PREDICTION
5. REPORT_GENERATION
Return JSON only.
```

---

## 10. Project Structure

```
matsci-copilot/
├── backend/
│   └── app/
│       ├── main.py
│       ├── api/
│       │   ├── chat.py
│       │   ├── materials.py
│       │   └── predict.py
│       ├── agents/
│       │   ├── graph.py          # LangGraph definition
│       │   ├── state.py          # AgentState TypedDict
│       │   └── prompts.py
│       ├── tools/
│       │   ├── rag_tool.py
│       │   ├── materials_project_tool.py
│       │   ├── pymatgen_tool.py
│       │   └── property_predictor_tool.py
│       ├── rag/
│       │   ├── ingest.py
│       │   ├── chunking.py
│       │   └── retriever.py
│       ├── ml/
│       │   ├── train.py
│       │   ├── predict.py
│       │   ├── evaluate.py
│       │   └── models/
│       ├── db/
│       │   ├── models.py
│       │   └── session.py
│       └── evals/
│           ├── rag_eval.py
│           ├── agent_eval.py
│           └── test_questions.json
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   └── src/
│       ├── App.tsx
│       ├── pages/
│       │   ├── ChatPage.tsx
│       │   ├── SearchPage.tsx
│       │   └── PredictionPage.tsx
│       └── components/
│           ├── CandidateTable.tsx
│           ├── SourcePanel.tsx
│           ├── ToolTracePanel.tsx
│           └── PredictionCard.tsx
│   ├── package.json
│   └── Dockerfile
├── docs/
│   ├── architecture.md
│   ├── data_sources.md
│   └── evaluation.md
├── docker-compose.yml
└── README.md
```

---

## 11. Implementation Phases

### Phase 0 — Working Web App (no AI)
**Goal:** Get the full stack running end-to-end before adding any intelligence.

Tasks:
- [ ] FastAPI backend with a `/health` and `/api/chat` stub endpoint (returns hardcoded response)
- [ ] React + Vite + Tailwind frontend with a working chat UI (sends message, displays reply)
- [ ] Basic layout: sidebar nav, ChatPage, empty SearchPage and PredictionPage
- [ ] Docker Compose wiring backend + frontend together
- [ ] `.env.example` with placeholder keys

Deliverable: `http://localhost:3000` loads, user types a message, gets back "Hello from MatSci Copilot."

---

### Phase 1 — Basic RAG
**Goal:** Replace the stub with real LLM answers grounded in ingested documents.

Tasks:
- [ ] Ingest 10–20 curated materials science documents into Chroma
- [ ] LangChain RAG chain: embed query → retrieve chunks → LLM answer
- [ ] Wire chain to `/api/chat`, return answer + source citations
- [ ] SourcePanel component in frontend to display citations
- [ ] Conversation history (in-memory per session)

Deliverable: Ask "What is energy above hull?" → grounded answer with cited sources.

---

### Phase 2 — Materials Project API Tool
**Goal:** Add access to real structured materials data.

Tasks:
- [ ] Materials Project API key setup, `mp-api` integration
- [ ] `materials_project_tool.py`: search by elements, band gap, formation energy, crystal system
- [ ] SQLite cache for search results (reduce latency, enable offline demo)
- [ ] `/api/materials/search` endpoint
- [ ] CandidateTable component in frontend
- [ ] Materials Search page with filter controls

Deliverable: Ask "Find stable Li-Fe-O oxide materials" → candidate table with real data.

---

### Phase 3 — ML Property Predictor
**Goal:** Add model-based property prediction alongside database lookup.

Tasks:
- [ ] Load matminer dataset (band gap or formation energy target)
- [ ] Featurize compositions with matminer, train RandomForest/XGBoost baseline
- [ ] Evaluate: MAE, RMSE, R², cross-validation; save model artifact
- [ ] `property_predictor_tool.py` + `/api/predict` endpoint
- [ ] PredictionCard component: predicted value, confidence, top feature importances
- [ ] Prediction page wired to endpoint

Deliverable: Input "LiFePO4" → predicted band gap with model metrics and feature breakdown.

---

### Phase 4 — LangGraph Orchestration
**Goal:** Replace the simple RAG chain with a full agentic pipeline that routes dynamically.

Tasks:
- [ ] Define `AgentState` TypedDict
- [ ] Build LangGraph: `classify_query → [tool nodes] → rank_candidates → generate_answer → validate_answer`
- [ ] Query classifier routes to one or more tools based on query type
- [ ] pymatgen tool for structure/composition analysis
- [ ] Conditional edges: multi-step queries chain tools automatically
- [ ] ToolTracePanel in frontend (shows which tools were called and why)
- [ ] Error handling and fallback nodes

Deliverable: One query — "Find stable oxide candidates with band gap 1–3 eV and explain tradeoffs" — triggers search + RAG + ranking + synthesis automatically.

---

### Phase 5 — Evaluation + Reliability
**Goal:** Measure how well the system actually works before calling it portfolio-ready.

Tasks:
- [ ] Write 30–50 test questions across four categories (RAG-only, DB search, ML prediction, multi-step)
- [ ] RAG eval: retrieval relevance, answer faithfulness, citation correctness
- [ ] Agent eval: tool-call accuracy, invalid tool-call rate, latency, cost
- [ ] ML eval: MAE, RMSE, R², cross-validation
- [ ] LangSmith tracing integration
- [ ] Hallucination checks (answer grounded in retrieved context?)

Deliverable: `evals/` folder in repo with scripts, `test_questions.json`, and documented metrics.

---

### Phase 6 — Deployment + Polish
**Goal:** Make it portfolio-ready and publicly accessible.

Tasks:
- [ ] Production Dockerfiles for backend and frontend
- [ ] Deploy backend (Render / Fly.io / AWS ECS) and frontend (Vercel)
- [ ] README with architecture diagram, setup instructions, example queries, results, limitations
- [ ] Demo screenshots or GIF
- [ ] Report Generator: markdown/PDF export of answer + candidates + citations
- [ ] Basic CI checks (lint, type check, eval smoke test)

Deliverable: Live URL, polished GitHub repo, portfolio-ready README.

---

## 12. Evaluation Plan

30–50 test questions across four categories:

| Category | Example | Expected behavior |
|----------|---------|------------------|
| RAG only | "What is energy above hull?" | Explain thermodynamic stability, cite source |
| DB search | "Find stable Li-Fe-O materials" | Call Materials Project API, return table |
| ML prediction | "Predict band gap for LiFePO4" | Call ML predictor, return value + confidence |
| Multi-step | "Find oxide candidates with band gap 1–3 eV and explain tradeoffs" | RAG + search + rank + generate |

**Metrics:** retrieval relevance, answer faithfulness, citation correctness, tool-call accuracy,
invalid tool-call rate, latency, cost, ML MAE/RMSE/R².

---

## 13. Key Design Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Orchestration | LangGraph | Explicit state machine, conditional routing, easier to debug than ReAct loops |
| Vector store | Chroma (MVP) | Zero-config local setup; swap to Qdrant/Weaviate if scale requires |
| ML baseline | RandomForest/XGBoost | Fast to train, interpretable features, good baseline before GNN models |
| DB | SQLite → PostgreSQL | Avoid infra complexity in MVP; migrate when multi-user or production |
| Tracing | LangSmith | Native LangChain integration, shows full agent trace for eval and debugging |

---

## 14. Future Extensions

- Multi-agent workflow: separate literature, data, prediction, and report agents
- Simulation integration: VASP input generation, DFT convergence guidance
- Active learning: suggest uncertain candidates, retrain on user feedback
- Graph neural networks: CGCNN, MEGNet, CHGNet, or MACE-style models
- Human-in-the-loop: user approves rankings, annotates candidates, edits reports
- Experiment planner: suggest lab validation paths with explicit caveats
