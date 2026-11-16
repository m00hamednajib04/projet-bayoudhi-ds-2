# TuniSkill-DID (Track 06) — UML Sequence Diagram
**Project:** Autonomous University-to-Industry Skills-Mismatch Auditor & W3C Verifiable Credential Marketplace  
**Course:** DS2 Capstone (2026–2027), ISG Tunis  
**Course Coordinator:** Chaouki Bayoudhi  
**Week 1 Deliverable:** Multi-Protocol Workflow & Credential Issuance  

---

## 1. Multi-Protocol Ingestion & W3C Credential Issuance Sequence

```mermaid
sequenceDiagram
    autonumber
    actor Student as 👨‍🎓 Student (ISG Tunis)
    participant Auth as 🔐 SimpleJWT Auth (/api/auth/)
    participant REST as 🌐 DRF ViewSet (/api/v1/)
    participant gRPC as ⚡ gRPC Server (:50051)
    participant Agent as 🤖 Auditor Swarm
    participant DB as 🗄️ PostgreSQL / SQLite
    participant GraphQL as 📊 Strawberry GraphQL (:8000/graphql)
    actor Auditor as 👨‍🏫 Mentor Auditor (Bayoudhi)
    participant Web3 as ⛓️ Local EVM Ledger

    Note over Student, Auth: 1. Registration & Authentication Phase
    Student->>Auth: POST /api/auth/register/ (username, role="STUDENT", institution="ISG Tunis")
    Auth->>DB: Create StakeholderUser + hash password + assign DID (did:tunis:student:*)
    Auth-->>Student: 201 Created + JWT Access & Refresh Tokens (with claims)

    Note over Student, REST: 2. Capstone Submission Phase
    Student->>REST: POST /api/v1/submissions/ (Bearer JWT, repo_url, commit_hash)
    REST->>REST: Validate GitHub URL & 40-char hexadecimal commit hash
    REST->>DB: Save ProjectSubmission (status="SUBMITTED")
    REST-->>Student: 201 Created (submission_id, status)

    Note over Student, gRPC: 3. High-Frequency Telemetry Ingestion Phase
    Student->>gRPC: StreamTelemetry (stream SkillTelemetryPacket: complexity, coverage, branch)
    gRPC->>DB: Persist SkillTelemetryReading (metric_type, value)
    alt Cyclomatic Complexity > 25.0
        gRPC-->>Student: IngestAck (anomaly_triggered=true, alert="High complexity detected")
    else Normal Complexity
        gRPC-->>Student: IngestAck (accepted_count=N, anomaly_triggered=false)
    end

    Note over Agent, DB: 4. Autonomous Repository Skills Audit
    Agent->>REST: POST /api/v1/skills-audit-trigger/ (submission_id)
    Agent->>Agent: Parse AST, imports (Django 6, Strawberry GraphQL, gRPC proto3, DID)
    Agent->>DB: Query SkillStandard taxonomy & match weights
    Agent->>DB: Create AuditFinding (skills_match_score=96.5%, verdict="COMPLIANT")

    Note over Auditor, GraphQL: 5. Auditor Review via Strawberry GraphQL DataLoader
    Auditor->>GraphQL: Query academicCohorts(institution: "ISG Tunis") { submissions { auditFinding } }
    GraphQL->>DB: Batch DataLoader query: 1 single SQL for all cohorts (Zero N+1!)
    DB-->>GraphQL: Return cohorts with nested submissions and findings
    GraphQL-->>Auditor: Render JSON hierarchy

    Note over Auditor, Web3: 6. W3C Verifiable Credential Anchoring Phase
    Auditor->>Web3: Sign & Anchor W3C VC JWT Hash
    Web3-->>Auditor: Return Transaction Hash (0x...) & Block Number
    Auditor->>DB: Save VerifiableCredentialReceipt (did_subject, issuer_did, tx_hash, is_verified=true)
    Auditor-->>Student: W3C Verifiable Credential Issued & Publicly Resolvable
```

---

## 2. Key Workflow Invariants

1. **Protocol Separation of Concerns:**
   - **REST:** CRUD operations, submission validation, registration, and webhook triggers.
   - **GraphQL + DataLoader:** Deep nested cohort/student hierarchy querying without N+1 query amplification.
   - **gRPC proto3:** Streaming automated telemetry (AST complexity, coverage) directly into the database.
2. **Cryptographic Integrity:**
   - Every student is assigned a W3C DID (`did:tunis:student:...`).
   - Every issued credential has an on-chain transaction hash and SHA-256 hash.
