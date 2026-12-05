# TuniSkill-DID (Track 06): Autonomous University-to-Industry Skills-Mismatch Auditor & W3C Credential Marketplace

> **Official DS2 Capstone Project (Academic Year 2026–2027)**  
> **Course:** *AI Engineering and Software Architecture in the Era of AI and AI Agents*  
> **Track:** **Track #06 — TuniSkill-DID**  
> **Target Audience:** 3rd Year Licence in Business Intelligence (`3-BI`) & Business Information Systems (`3-BIS`)  
> **Institution:** Higher Institute of Management of Tunis (**ISG Tunis**) — University of Tunis  
> **Academic Coordinator:** Chaouki Bayoudhi  
> **Core Stack:** Python 3.11 · Django 6 · DRF + SimpleJWT · Strawberry GraphQL (DataLoader) · gRPC (`proto3`) · IsolationForest · FastMCP · LangGraph · Solidity (`Foundry Anvil`) · Web3.py · n8n · Streamlit

---

## Key Academic Dates (DS2 2026–2027)

| Milestone | Date & Time | Details |
| :--- | :--- | :--- |
| **Project Kickoff** | **Tuesday, November 10, 2026** | Start of the 4-Week Engineering Schedule |
| **Final Submission Deadline** | **Tuesday, December 8, 2026 at 23:59 (Tunis Time)** | Submit single `.zip` or `.rar` archive to `homework.isg@gmail.com` |
| **In-Class Oral Defenses** | **Wednesday, Dec 9 – Friday, Dec 11, 2026** | Live code walkthrough, parameter modification & individual Q&A |

---

## System Architecture Overview (6 Layers)

```text
+---------------------------------------------------------------------------------------------------+
|                   LAYER 6: PROGRAMMATIC COMMAND CENTER & BOUNDARY AUTOMATION                      |
|     Streamlit + Plotly Geospatial Cockpit (Port 8501)  |  n8n GitHub & VC Webhook Workflows       |
+-------------------------------------------+-------------------------------------------------------+
                                            |
                    REST (JSON) / Strawberry GraphQL (/graphql/) / gRPC (:50051)
                                            v
+---------------------------------------------------------------------------------------------------+
|                 LAYER 1: MULTI-PROTOCOL DJANGO 6 CORE & CUSTOM JWT RBAC GATEWAY                   |
|  - StakeholderUser (4 Roles: STUDENT, MENTOR_AUDITOR, ENTERPRISE_RECRUITER, AGENT_SERVICE)        |
|  - DRF ViewSets + Registration + SimpleJWT Claims (role, university_or_company, did_identifier)   |
|  - Strawberry GraphQL Schema + Batch DataLoaders (Zero N+1 SQL Queries)                           |
|  - gRPC Binary Servicer (proto3 on Port 50051) <--- University Skills Telemetry Simulator         |
+-------------------+-----------------------------------+-------------------------------------------+
                    |                                   |
                    v                                   v
+---------------------------------------+   +-------------------------------------------------------+
| LAYER 2: CODE TELEMETRY ML ANOMALY    |   | LAYER 3 & 4: STATEFUL LANGGRAPH AGENT + FASTMCP       |
| - IsolationForest on complexity,      |   | - Cyclic StateGraph (Darja Intake -> Anomaly Check    |
|   test coverage & commit velocity     |   |   -> FastMCP Skill Audit -> Policy Self-Correction    |
| - Precision / Recall / F1 Harness     |   |   -> ZK Verifiable Credential Anchor -> Synthesis)    |
+---------------------------------------+   +---------------------------+---------------------------+
                                                                        |
                                                       Web3.py + Salted SHA-256 Witness
                                                                        v
+---------------------------------------------------------------------------------------------------+
|              LAYER 5: W3C VERIFIABLE CREDENTIALS & SOLIDITY SMART CONTRACT LEDGER                 |
|  TuniSovereignLedger.sol on Local Foundry Anvil (Port 8545, ChainID 31337)                        |
|  Verifies: verifiedScoreBasisPoints <= maxAllowedBasisPoints without leaking private student code |
+---------------------------------------------------------------------------------------------------+
```

---

## Repository Structure

```text
ds2/
├── backend/
│   ├── manage.py
│   ├── tunisovereign_project/             # Django settings (.env), URLs, WSGI, ASGI
│   └── tunisovereign_core/
│       ├── models.py                      # StakeholderUser, Cohort, SkillStandard, ProjectSubmission, AuditFinding, VerifiableCredentialReceipt, SkillTelemetryReading
│       ├── api_rest.py                    # DRF ViewSets, Auth Register/Login, /api/v1/skills-audit-trigger/
│       ├── schema_graphql.py              # Strawberry GraphQL + DataLoader batching
│       ├── ml_anomaly.py                  # IsolationForest code telemetry anomaly detector
│       └── management/commands/seed_data.py
├── agent/
│   ├── langgraph_agent.py                 # 6-node stateful LangGraph Skills Auditor + Self-Correction
│   └── skills/
│       ├── darja_llm_service.py           # Tunisian Darja/Arabizi intent parser (Groq + fallback)
│       └── tunisovereign_skills.py        # DarjaDialectParserSkill, TelemetryAnomalySkill, ZKContractSettlementSkill
├── mcp_server/
│   └── tunisovereign_mcp.py               # FastMCP server (skill standards resource + audit tools)
├── protos/tunisovereign.proto             # Contract-first proto3 SkillTelemetryPacket
├── grpc_service/server.py                 # Binary gRPC ingestion server (port 50051)
├── contracts/
│   ├── TuniSovereignLedger.sol            # Solidity ^0.8.20 W3C VC ZK anchor contract
│   └── web3_zk_client.py                  # Web3.py salted commitment client
├── dashboard/streamlit_command_center.py  # Streamlit + Plotly Tunisian university cockpit
├── simulator/tunisian_simulator.py        # Multi-university gRPC telemetry stream simulator
├── workflows/tunisovereign_n8n_boundary_workflow.json
├── presentation/
│   ├── TuniSkill_DID_DS2_Defense_Slides.pptx
│   ├── generate_slides.py
│   └── DEMO_VIDEO_SCRIPT.md
├── reports/
│   ├── WEEK_1_DELIVERABLE.md
│   ├── UML_CLASS_DIAGRAM.md
│   └── UML_SEQUENCE_DIAGRAM.md
├── tests/test_e2e_pipeline.py             # End-to-end automated Pytest suite (12/12 passing)
├── launch.ps1                             # Interactive PowerShell launcher (auto-selects py -3.11)
└── package_submission.py                  # One-click submission archiver
```

---

## Step-by-Step Testing Guide (Python 3.11)

1. **Run the Full Automated Test Suite (12/12 Passed):**
   ```powershell
   py -3.11 -m pytest tests/test_e2e_pipeline.py -v
   ```
2. **Run Django System Check & Seed Data:**
   ```powershell
   py -3.11 backend/manage.py check
   py -3.11 backend/manage.py migrate
   py -3.11 backend/manage.py seed_data
   ```
3. **Run the ML Anomaly Benchmark:**
   ```powershell
   py -3.11 backend/tunisovereign_core/ml_anomaly.py
   ```
4. **Run the LangGraph Skills-Auditor Self-Correction Loop:**
   ```powershell
   py -3.11 agent/langgraph_agent.py
   ```
5. **Run the Web3 Zero-Knowledge Credential Prover:**
   ```powershell
   py -3.11 contracts/web3_zk_client.py
   ```
6. **Launch Interactive Cockpit / Servers:**
   ```powershell
   .\launch.ps1
   ```
   - Streamlit Cockpit: `http://localhost:8501`
   - REST API: `http://localhost:8000/api/v1/submissions/`
   - GraphQL Playground: `http://localhost:8000/graphql/`
   - gRPC Servicer: `localhost:50051`

---

## Package for Submission
```powershell
py -3.11 package_submission.py
```
Generates `TuniSkill_DID_Track06_Submission_ISG_2026.zip` ready to send to `homework.isg@gmail.com`.
