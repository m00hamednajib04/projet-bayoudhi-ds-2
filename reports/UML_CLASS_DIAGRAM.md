# TuniSkill-DID (Track 06) — UML Class Diagram
**Project:** Autonomous University-to-Industry Skills-Mismatch Auditor & W3C Verifiable Credential Marketplace  
**Course:** DS2 Capstone (2026–2027), ISG Tunis  
**Course Coordinator:** Chaouki Bayoudhi  
**Week 1 Deliverable:** Multi-Protocol Architecture, RBAC & Core Models  

---

## 1. Class Diagram (Mermaid)

```mermaid
classDiagram
    direction TB

    class StakeholderUser {
        +UUID id
        +String username
        +String email
        +Role role
        +String university_or_company
        +String governorate
        +String wallet_address
        +String did_identifier
        +String preferred_dialect
        +Boolean is_staff
        +Boolean is_superuser
        +set_password(raw_password)
        +check_password(raw_password)
    }

    class Role {
        <<enumeration>>
        STUDENT
        MENTOR_AUDITOR
        ENTERPRISE_RECRUITER
        AGENT_SERVICE
    }

    class Cohort {
        +UUID id
        +String name
        +String institution
        +String governorate
        +String academic_year
        +Integer target_skills_count
    }

    class SkillStandard {
        +String code
        +String name
        +Category category
        +Float industry_demand_weight
        +Boolean is_active
    }

    class Category {
        <<enumeration>>
        AI_ENGINEERING
        SOFTWARE_ARCHITECTURE
        BLOCKCHAIN_ZK
        DATA_INTELLIGENCE
    }

    class ProjectSubmission {
        +UUID id
        +String project_title
        +URL github_repo_url
        +String commit_hash
        +DateTime submitted_at
        +Status status
        +Integer code_lines_count
        +Float complexity_score
    }

    class SubmissionStatus {
        <<enumeration>>
        SUBMITTED
        IN_AUDIT
        SKILLS_VERIFIED
        REMEDIATION_REQUIRED
    }

    class AuditFinding {
        +UUID id
        +JSON detected_skills_json
        +JSON missing_critical_skills_json
        +Float skills_match_score
        +Float plagiarism_risk_score
        +Verdict audit_verdict
        +DateTime created_at
    }

    class AuditVerdict {
        <<enumeration>>
        COMPLIANT
        MISMATCH_DETECTED
    }

    class VerifiableCredentialReceipt {
        +UUID id
        +String did_subject
        +String issuer_did
        +String w3c_vc_jwt_hash
        +String on_chain_tx_hash
        +Integer block_number
        +String network_name
        +Boolean is_verified_on_chain
        +DateTime issued_at
    }

    class SkillTelemetryReading {
        +UUID id
        +DateTime timestamp
        +MetricType metric_type
        +Float value
        +String ingestion_protocol
    }

    class MetricType {
        <<enumeration>>
        COMMIT_ACTIVITY
        CODE_COMPLEXITY
        TEST_COVERAGE
        SKILL_INVOCATION
    }

    StakeholderUser --> Role : has role
    SkillStandard --> Category : categorised by
    ProjectSubmission --> SubmissionStatus : current state
    AuditFinding --> AuditVerdict : conclusion
    SkillTelemetryReading --> MetricType : measured metric

    Cohort "1" o-- "0..*" ProjectSubmission : enrolls
    StakeholderUser "1" <-- "0..*" ProjectSubmission : submitted by (STUDENT)
    ProjectSubmission "1" *-- "0..*" AuditFinding : evaluated in
    StakeholderUser "1" <-- "0..*" AuditFinding : audited by (AUDITOR / AGENT)
    ProjectSubmission "1" -- "0..1" VerifiableCredentialReceipt : anchors
    StakeholderUser "1" <-- "0..*" VerifiableCredentialReceipt : awarded to (STUDENT)
    ProjectSubmission "1" *-- "0..*" SkillTelemetryReading : streams
```

---

## 2. Model Roles and Responsibilities

| Model | Scope & Responsibility |
| :--- | :--- |
| **`StakeholderUser`** | Unified Django 6 custom user with 4 RBAC roles (`STUDENT`, `MENTOR_AUDITOR`, `ENTERPRISE_RECRUITER`, `AGENT_SERVICE`), carrying DID identifiers and EVM wallet addresses. |
| **`Cohort`** | Academic cohort tracking university institution (ISG Tunis, INSAT, ESPRIT, etc.), governorate, and target skills count. |
| **`SkillStandard`** | Taxonomy of national industry skill requirements with demand weighting (e.g. Django 6, GraphQL DataLoader, gRPC, Solidity, AI Swarms). |
| **`ProjectSubmission`** | Student capstone project submission with verified GitHub repository URL, 40-character commit hash, code metrics, and status. |
| **`AuditFinding`** | Result of the autonomous repository audit comparing detected skills vs industry requirements, computing match score and verdict. |
| **`VerifiableCredentialReceipt`** | Cryptographic W3C Verifiable Credential anchored on-chain with SHA-256 JWT hash, student DID subject, and EVM transaction hash. |
| **`SkillTelemetryReading`** | High-frequency telemetry packets ingested via gRPC streaming (`localhost:50051`) tracking cyclomatic complexity and commit velocity. |
