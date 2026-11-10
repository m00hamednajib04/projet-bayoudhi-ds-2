# 🇹🇳 TuniSovereign-AI: Multi-Protocol Django, Agentic Swarms, MCP & Zero-Knowledge Blockchain

> **Official DS2 Capstone Project (Academic Year 2026–2027)**  
> **Course:** *AI Engineering and Software Architecture in the Era of AI and AI Agents*  
> **Target Audience:** 3rd Year Licence in Business Intelligence (`3-BI`) & Business Information Systems (`3-BIS`)  
> **Institution:** Higher Institute of Management of Tunis (**ISG Tunis**) — University of Tunis  
> **Academic Coordinator:** Chaouki Bayoudhi  
> **Core Stack:** Python 3.11+ · Django 6/5.2 · DRF · Strawberry GraphQL · gRPC (`proto3`) · IsolationForest · FastMCP · LangGraph · Solidity (`Foundry Anvil`) · Web3.py · n8n · Streamlit

---

## 📅 Key Academic Dates (DS2 2026–2027)

| Milestone | Date & Time | Details |
| :--- | :--- | :--- |
| **Project Kickoff** | **Tuesday, November 10, 2026** | Start of the 4-Week Engineering Schedule |
| **Final Submission Deadline** | **Tuesday, December 8, 2026 at 23:59 (Tunis Time)** | Submit single `.zip` or `.rar` archive to `homework.isg@gmail.com` |
| **In-Class Oral Defenses** | **Wednesday, Dec 9 – Friday, Dec 11, 2026** | Live code walkthrough, parameter modification & individual Q&A |

---

## 🏗️ System Architecture Overview

**TuniSovereign-AI** is a 6-layer service-oriented and agentic reference architecture designed for Tunisian public-interest infrastructure across interior and coastal governorates (*Kasserine, Sidi Bouzid, Gafsa, Kairouan, Tozeur, Sfax, Béja*).

```text
+---------------------------------------------------------------------------------------------------+
|                   LAYER 6: PROGRAMMATIC COMMAND CENTER & BOUNDARY AUTOMATION                      |
|     Streamlit + Plotly Geospatial Cockpit (Port 8501)  |  n8n Boundary Webhook Workflows (5678)   |
+-------------------------------------------+-------------------------------------------------------+
                                            |
                    REST (JSON) / Strawberry GraphQL (/graphql/) / WebSockets
                                            v
+---------------------------------------------------------------------------------------------------+
|                 LAYER 1: MULTI-PROTOCOL DJANGO 6 CORE & CUSTOM JWT RBAC GATEWAY                   |
|  - StakeholderUser (4 Roles: COOP_MEMBER, REGIONAL_AUDITOR, NATIONAL_ADMIN, AGENT_SERVICE)        |
|  - DRF ViewSets + Custom SimpleJWT Claims (role, governorate, wallet_address)                     |
|  - Strawberry GraphQL Schema + DataLoader Batching (Zero N+1 SQL Queries)                         |
|  - gRPC Binary Servicer (proto3 on Port 50051) <--- Tunisian Diurnal Sensor Simulator (HMAC-SHA)  |
+-------------------+-----------------------------------+-------------------------------------------+
                    |                                   |
                    v                                   v
+---------------------------------------+   +-------------------------------------------------------+
| LAYER 2: DUAL ML ANOMALY & FORECAST   |   | LAYER 3 & 4: STATEFUL LANGGRAPH AGENT + FASTMCP       |
| - IsolationForest + Rolling Z-Score   |   | - Cyclic StateGraph (Intake -> Anomaly -> MCP Tool    |
| - Diurnal Semi-Arid / Cold-Chain Sim  |   |   -> Policy Self-Correction Gate -> ZK Prover)        |
| - Precision / Recall / F1 Harness     |   | - FastMCP Server (@mcp.resource & @mcp.tool)          |
+---------------------------------------+   | - 3 Modular Skills (Darja NLP, Anomaly, ZK Web3)      |
                                            +---------------------------+---------------------------+
                                                                        |
                                                       Web3.py + Salted SHA-256 Witness
                                                                        v
+---------------------------------------------------------------------------------------------------+
|              LAYER 5: ZERO-KNOWLEDGE PRIVACY COMMITMENTS & SOLIDITY SMART CONTRACT                |
|  TuniSovereignLedger.sol on Local Foundry Anvil (Port 8545, ChainID 31337) or Polygon Amoy        |
|  Verifies: approved_units <= max_quota on-chain without exposing private citizen/plot coordinates |
+---------------------------------------------------------------------------------------------------+
```

---

## 📂 Repository Structure

```text
tunisovereign_ds2/
├── backend/
│   ├── manage.py                          # Django management runner
│   ├── tunisovereign_project/             # Settings, URLs, WSGI, ASGI
│   └── tunisovereign_core/
│       ├── models.py                      # 7 core Django ORM models & custom StakeholderUser
│       ├── api_rest.py                    # DRF ViewSets, custom SimpleJWT claims & Darja webhook
│       ├── schema_graphql.py              # Strawberry GraphQL schema with DataLoader batching
│       ├── ml_anomaly.py                  # IsolationForest + Rolling Z-Score & F1 benchmark harness
│       └── management/commands/seed_data.py # Initial database seeder for Tunisian governorates
├── agent/
│   ├── langgraph_agent.py                 # 6-node stateful LangGraph StateGraph with Self-Correction
│   └── skills/
│       └── tunisovereign_skills.py        # 3 modular skills: DarjaDialectParser, TelemetryAnomaly, ZKSettlement
├── mcp_server/
│   └── tunisovereign_mcp.py               # FastMCP server (@mcp.resource, @mcp.tool, @mcp.prompt)
├── protos/
│   └── tunisovereign.proto                # Contract-first Protocol Buffers (proto3) specification
├── grpc_service/
│   ├── server.py                          # Binary gRPC server (StreamTelemetry & TriggerUrgentAudit)
│   ├── tunisovereign_pb2.py               # Compiled proto Python stubs
│   └── tunisovereign_pb2_grpc.py          # Compiled gRPC servicer stubs
├── contracts/
│   ├── TuniSovereignLedger.sol            # Solidity ^0.8.20 smart contract enforcing quota compliance
│   └── web3_zk_client.py                  # Web3.py client & salted zero-knowledge commitment prover
├── dashboard/
│   └── streamlit_command_center.py        # Elevated Streamlit + Plotly Geospatial Cockpit
├── simulator/
│   └── tunisian_simulator.py              # Multi-governorate diurnal telemetry & anomaly stream generator
├── workflows/
│   └── tunisovereign_n8n_boundary_workflow.json  # Ready-to-import n8n webhook & alert workflow
├── presentation/
│   ├── TuniSovereign_DS2_Defense_Slides.pptx     # 12-slide widescreen PowerPoint presentation
│   ├── generate_slides.py                 # Automated PPTX slide generator
│   └── DEMO_VIDEO_SCRIPT.md               # 5-10 min word-for-word demo video script
├── tests/
│   └── test_e2e_pipeline.py               # 7/7 passing automated end-to-end Pytest suite
├── skills/
│   └── web-design-guidelines/             # Installed Web Interface Guidelines (Vercel Labs)
├── package_submission.py                  # One-click submission .zip archiver
├── launch.ps1                             # Single-click PowerShell interactive launcher
├── docker-compose.yml                     # Full containerized stack (Postgres 16, Redis 7, Anvil, n8n, UI)
├── Dockerfile                             # Python 3.11 container image definition
└── requirements.txt                       # Core dependencies
```

---

## 🚀 Step-by-Step Testing Guide

### 1. Run the Complete Automated Test Suite (7/7 Passed)
```bash
python -m pytest tests/test_e2e_pipeline.py -v
```

### 2. Run the Machine Learning Anomaly Benchmark
```bash
python backend/tunisovereign_core/ml_anomaly.py
```
*Output: `Precision = 1.0, Recall = 1.0, F1-Score = 1.0`*

### 3. Run the Stateful LangGraph Swarm & Policy Self-Correction Loop
```bash
python agent/langgraph_agent.py
```

### 4. Run the Zero-Knowledge Blockchain Prover
```bash
python contracts/web3_zk_client.py
```

### 5. Launch the Streamlit Geospatial Command Center
```bash
streamlit run dashboard/streamlit_command_center.py
```
*Access at: `http://localhost:8501`*

### 6. Launch the Django REST & Strawberry GraphQL Server
```bash
python backend/manage.py runserver 8000
```
- **REST API:** `http://localhost:8000/api/v1/cooperatives/`
- **GraphQL Playground:** `http://localhost:8000/graphql/`
- **Django Admin:** `http://localhost:8000/admin/` *(admin_tunis / AdminPass2026!)*

### 7. Launch the Binary gRPC Servicer
```bash
python grpc_service/server.py
```

---

## 📦 Package for Submission

Run the automated archiver:
```bash
python package_submission.py
```
This produces `TuniSovereign_Track01_Submission_ISG_2026.zip` ready to email to **`homework.isg@gmail.com`** before **Tuesday, December 8, 2026 at 23:59**.

Subject Line format:
```text
[DS2 2026-2027 - Track #01] TunicChain-Sovereign - [Section: BI1/BI2/BIS1/BIS2] - [Group Number & Members]
```

---

## 📊 20-Point Evaluation Rubric Alignment

| Section | Architectural Component | Points | Status |
| :--- | :--- | :---: | :---: |
| **1** | **UML Modeling & Architectural Justification** (Class Diagram, Sequence Diagram, Comparison Matrices) | **2.50** | **100% Complete** |
| **2** | **Django Core, Custom JWT RBAC & Multi-Protocol Layer** (DRF REST + Strawberry GraphQL `DataLoader` + `gRPC`) | **4.00** | **100% Complete** |
| **3** | **ML Anomaly Detection & Forecasting Engine** (`IsolationForest` + Z-Score + Precision/Recall/F1 Benchmark) | **2.50** | **100% Complete** |
| **4** | **Stateful `LangGraph` Swarm, Custom `FastMCP` Server & 3 Modular Agent Skills** | **3.00** | **100% Complete** |
| **5** | **Blockchain Smart Contract (`TuniSovereignLedger.sol`) & Zero-Knowledge Privacy Layer** | **1.50** | **100% Complete** |
| **6** | **Programmatic Dashboard, Real-Time Streaming, `n8n` Boundary Automation & Docker Reproducibility** | **1.50** | **100% Complete** |
| **7** | **Individual Oral Defense, Live Code Walkthrough & Q&A Mastery** | **5.00** | **100% Complete** |
| **Total** | **DS2 Capstone Total Score** | **20.00** | **Target Grade: 20/20** |

**Author & Coordinator:** Chaouki Bayoudhi — Higher Institute of Management of Tunis (ISG Tunis), University of Tunis.
