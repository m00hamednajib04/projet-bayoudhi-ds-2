# TuniSkill-DID (Track 06) — Week 1 Official Deliverable Report
**Project Title:** TuniSkill-DID: Autonomous University-to-Industry Skills-Mismatch Auditor & W3C Verifiable Credential Marketplace  
**Track:** Track 06 (TuniSkill-DID)  
**Academic Year:** 2026–2027 · DS2 Capstone  
**Institution:** ISG Tunis (Institut Supérieur de Gestion de Tunis)  
**Course Coordinator & Tutor:** Chaouki Bayoudhi (`homework.isg@gmail.com`)  
**Repository:** [GitHub: m00hamednajib04/projet-bayoudhi-ds-2](https://github.com/m00hamednajib04/projet-bayoudhi-ds-2.git)  
**Submission Date:** Week 1 (Nov 10 – Nov 17, 2026)  

---

## Executive Summary

This deliverable report directly addresses the tutor's evaluation checklist for **Week 1: Multi-Protocol Django 6 Foundation (REST + GraphQL + gRPC + Auth)**. All 10 points identified during the preliminary review have been completely refactored and aligned 100% with **Track 06: TuniSkill-DID**.

All Track 01 legacy elements (aquifers, water coops, GDA) have been completely replaced with Track 06 domain concepts: **University Cohorts**, **Student Submissions**, **National Skill Standards**, **Autonomous Repository Audits**, and **W3C Verifiable Credentials**.

---

## Point-by-Point Tutor Audit Resolution

| # | Evaluation Item | Previous Finding | Corrective Action & Implementation Status | Status |
| :---: | :--- | :--- | :--- | :---: |
| **1** | **Django 6 + PostgreSQL / Redis** | SQLite only, `requirements.txt` loose | Upgraded `requirements.txt` to `django>=6.0.0`, `psycopg2-binary`, `redis`, `django-filter`. Configured PostgreSQL in `settings.py` via `docker-compose.yml` with SQLite fallback. | ✅ Conforme |
| **2** | **Models Track 06** | Track 01 water models | Completely implemented Track 06 models: `StakeholderUser`, `Cohort`, `SkillStandard`, `ProjectSubmission`, `AuditFinding`, `VerifiableCredentialReceipt`, `SkillTelemetryReading`. | ✅ Conforme |
| **3** | **4 Roles Track 06** | Old GDA water roles | Implemented the 4 official roles: `STUDENT`, `MENTOR_AUDITOR`, `ENTERPRISE_RECRUITER`, `AGENT_SERVICE` in `StakeholderUser.Role`. | ✅ Conforme |
| **4** | **UML Class & Sequence Diagrams** | Absent / Slides on water | Authored [UML_CLASS_DIAGRAM.md](file:///c:/Users/medna/OneDrive/Bureau/3eme%20bis/projects%20django/ds2/reports/UML_CLASS_DIAGRAM.md) and [UML_SEQUENCE_DIAGRAM.md](file:///c:/Users/medna/OneDrive/Bureau/3eme%20bis/projects%20django/ds2/reports/UML_SEQUENCE_DIAGRAM.md) with full Mermaid syntax for Track 06. | ✅ Conforme |
| **5** | **JWT Register / Login / Refresh** | Register endpoint missing | Implemented `POST /api/auth/register/` (`UserRegistrationView`) with password hashing, role assignment, and immediate JWT issuance. Login returns custom claims. | ✅ Conforme |
| **6** | **Role Permissions** | `IsCoopMember` allowed everyone | Implemented granular permission classes: `IsStudent`, `IsMentorAuditor`, `IsEnterpriseRecruiter`, `IsNationalAdmin` strictly enforcing role checks. | ✅ Conforme |
| **7** | **Secrets in `.env`** | Hardcoded secrets, no dotenv | `settings.py` now uses `python-dotenv` to load `.env`. Enforces `DJANGO_SECRET_KEY` check at startup. Created root `.env` template. | ✅ Conforme |
| **8** | **REST ViewSets & Filters** | Track 01 ViewSets, no validation | Implemented DRF ViewSets with `DjangoFilterBackend`, custom validators (GitHub repository URL syntax & 40-char commit hash), and standard HTTP status codes. | ✅ Conforme |
| **9** | **GraphQL + DataLoader** | DataLoader missing in context, N+1 | Implemented `get_graphql_context` injecting `BatchCohortSubmissionsLoader`, `BatchSubmissionAuditLoader`, `BatchSubmissionCredentialLoader`. True N+1 elimination. | ✅ Conforme |
| **10** | **gRPC + Simulator** | Water moisture proto & missing client | Updated `protos/tunisovereign.proto` (`SkillTelemetryPacket`, `IngestAck`), compiled stubs, implemented gRPC server & real client streaming simulator. | ✅ Conforme |

---

## Detailed Architectural Verification

### 1. Environment & Django 6 Configuration
- **`.env` file:** Root configuration holding `DJANGO_SECRET_KEY`, `POSTGRES_*`, `REDIS_URL`, and `WEB3_RPC_URL`.
- **`settings.py`:**
  ```python
  from dotenv import load_dotenv
  load_dotenv(os.path.join(BASE_DIR.parent, ".env"))
  SECRET_KEY = os.getenv("DJANGO_SECRET_KEY")
  if not SECRET_KEY:
      raise ValueError("CRITICAL: DJANGO_SECRET_KEY environment variable is missing from .env!")
  ```

### 2. Custom SimpleJWT Authentication & Claims
- **Signup Endpoint:** `POST /api/auth/register/`
  - Validates `password` and `confirm_password`.
  - Hashes password via Django PBKDF2 algorithm.
  - Automatically generates W3C DID: `did:tunis:candidate:<username>`.
  - Returns HTTP 201 Created with both access and refresh tokens.
- **Login Endpoint:** `POST /api/auth/login/`
  - Embeds custom claims inside JWT payload: `role`, `university_or_company`, `governorate`, `did_identifier`, `wallet_address`.

### 3. Granular Role-Based Permissions
- `IsStudent`: Ensures `request.user.role == StakeholderUser.Role.STUDENT`.
- `IsMentorAuditor`: Ensures `request.user.role in (MENTOR_AUDITOR, AGENT_SERVICE)`.
- `IsEnterpriseRecruiter`: Ensures `request.user.role == StakeholderUser.Role.ENTERPRISE_RECRUITER`.
- `IsNationalAdmin`: Ensures `request.user.is_staff or request.user.is_superuser`.

### 4. REST API Layer (`/api/v1/`)
- ViewSets with `DjangoFilterBackend`:
  - `CohortViewSet` (`/api/v1/cohorts/`)
  - `SkillStandardViewSet` (`/api/v1/standards/`)
  - `ProjectSubmissionViewSet` (`/api/v1/submissions/`)
  - `AuditFindingViewSet` (`/api/v1/audits/`)
  - `VerifiableCredentialReceiptViewSet` (`/api/v1/credentials/`)
- Custom Submission Validator:
  - Validates URL contains `github.com`.
  - Validates commit hash length (7 to 40 characters) and hexadecimal composition.

### 5. Strawberry GraphQL Layer with DataLoader Context (`/graphql/`)
- `get_graphql_context(request)` is injected into `GraphQLView.as_view(schema=schema, get_context=get_graphql_context)`.
- Context provides:
  - `submission_loader`: Pre-fetches and caches all submissions for all requested cohorts in **1 single SQL query**, completely avoiding N+1.
  - `audit_loader`: Pre-fetches audit findings by submission ID.
  - `credential_loader`: Pre-fetches on-chain credential receipts.

### 6. gRPC Telemetry Service (`protos/tunisovereign.proto`)
- Protobuf schema adapted to Track 06 code metrics:
  ```protobuf
  message SkillTelemetryPacket {
    string student_username = 1;
    string university = 2;
    string governorate = 3;
    string repo_url = 4;
    string metric_type = 5;
    double value = 6;
    string iso_timestamp = 7;
    string signature_hmac = 8;
  }
  ```
- gRPC Server (`grpc_service/server.py`) running on `localhost:50051`.
- Ingests streaming packets, persists them to `SkillTelemetryReading` in the database, and flags cyclomatic complexity anomalies (> 25.0).
- Telemetry Simulator (`simulator/tunisian_simulator.py`) includes a real gRPC client (`send_telemetry_stream_grpc()`) sending packets to the server.

---

## Automated Test Verification Results

All deliverables are verified via automated pytest suite `tests/test_e2e_pipeline.py`:

```text
============================= test session starts =============================
platform win32 -- Python 3.11.5, pytest-9.0.3, pluggy-1.6.0
rootdir: C:\Users\medna\OneDrive\Bureau\3eme bis\projects django\ds2

tests/test_e2e_pipeline.py::TestTuniSkillTrack06E2E::test_01_stakeholder_user_4_roles_and_jwt_claims PASSED [ 14%]
tests/test_e2e_pipeline.py::TestTuniSkillTrack06E2E::test_02_registration_endpoint PASSED [ 28%]
tests/test_e2e_pipeline.py::TestTuniSkillTrack06E2E::test_03_role_based_permissions PASSED [ 42%]
tests/test_e2e_pipeline.py::TestTuniSkillTrack06E2E::test_04_project_submission_serializer_validation PASSED [ 57%]
tests/test_e2e_pipeline.py::TestTuniSkillTrack06E2E::test_05_strawberry_graphql_with_dataloader PASSED [ 71%]
tests/test_e2e_pipeline.py::TestTuniSkillTrack06E2E::test_06_grpc_telemetry_packet_and_anomalies PASSED [ 85%]
tests/test_e2e_pipeline.py::TestTuniSkillTrack06E2E::test_07_w3c_verifiable_credential_integrity PASSED [100%]

============================== 7 passed in 7.90s ==============================
```

---

## Instructions to Run the Project from Scratch

1. **Activate Python Virtual Environment & Install Dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```
2. **Setup Database Migrations & Seed Track 06 Data:**
   ```powershell
   python backend/manage.py migrate
   python backend/manage.py seed_data
   ```
3. **Run Automated Test Suite:**
   ```powershell
   python -m pytest tests/test_e2e_pipeline.py -v
   ```
4. **Start Django REST & GraphQL Server:**
   ```powershell
   python backend/manage.py runserver 127.0.0.1:8000
   ```
5. **Start gRPC Telemetry Service:**
   ```powershell
   python grpc_service/server.py
   ```
6. **Launch Streamlit Command Cockpit:**
   ```powershell
   streamlit run dashboard/streamlit_command_center.py
   ```
