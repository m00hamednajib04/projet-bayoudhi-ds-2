"""
TuniSkill-DID (Track 06) Defense Slide Deck Generator (.pptx)
Higher Institute of Management of Tunis (ISG Tunis) - DS2 Capstone (2026-2027)
Course: AI Engineering and Software Architecture in the Era of AI and AI Agents
Course Coordinator: Chaouki Bayoudhi
Track 06: TuniSkill-DID (Autonomous Skills-Mismatch Auditor & W3C Credential Marketplace)
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN


def build_defense_presentation(output_path: str = "presentation/TuniSkill_DID_DS2_Defense_Slides.pptx"):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    COLOR_RED = RGBColor(231, 0, 19)
    COLOR_DARK = RGBColor(24, 30, 42)
    COLOR_WHITE = RGBColor(255, 255, 255)
    COLOR_GRAY = RGBColor(100, 110, 120)
    COLOR_LIGHT = RGBColor(245, 247, 250)

    slides_data = [
        {
            "title": "🇹🇳 TuniSkill-DID",
            "subtitle": "Autonomous University-to-Industry Skills-Mismatch Auditor & W3C Verifiable Credential Marketplace\n\nTrack 06: TuniSkill-DID\nHigher Institute of Management of Tunis (ISG Tunis) — DS2 Capstone 2026–2027\nAcademic Coordinator: Chaouki Bayoudhi",
            "bullets": [],
            "bg": COLOR_DARK,
            "is_title": True,
        },
        {
            "title": "1. Problem Statement: The Tunisian Tech Skills Gap",
            "subtitle": "Bridging Academic Curricula with Modern Industry Needs (Vermeg, Sofrecom, Instadeep)",
            "bullets": [
                "The Challenge: University curricula often lag behind high-growth industry demands (Distributed Protocols, Web3, Agentic Swarms).",
                "Lack of Verifiable Proof: Traditional paper diplomas and unverified CVs fail to certify hands-on code competence.",
                "Recruitment Friction: Tech enterprises spend months evaluating junior talent through repetitive, costly assessments.",
                "Our Solution: An autonomous multi-protocol platform auditing student Git repositories, measuring skill alignment, and issuing tamper-proof W3C Verifiable Credentials.",
            ],
            "bg": COLOR_WHITE,
        },
        {
            "title": "2. High-Level System Architecture (6 Layers)",
            "subtitle": "Modular Separation of Concerns from Protocol Ingress to On-Chain Settlement",
            "bullets": [
                "Layer 1: Multi-Protocol Django 6 Core (REST ViewSets, Strawberry GraphQL, gRPC proto3).",
                "Layer 2: Custom SimpleJWT Authentication with 4 RBAC Roles (Student, Mentor, Recruiter, Agent).",
                "Layer 3: Autonomous Repository Skills Auditor Agent (AST parsing, code metrics, mismatch detection).",
                "Layer 4: Strawberry GraphQL Schema with batch DataLoaders (Strict Zero N+1 SQL Queries).",
                "Layer 5: W3C Verifiable Credentials & Decentralized Identifiers (did:tunis:*) with On-Chain Anchor.",
                "Layer 6: Interactive Command Cockpit (Streamlit, OpenStreetMap Geospatial Hubs, Radar Charts).",
            ],
            "bg": COLOR_WHITE,
        },
        {
            "title": "3. Multi-Protocol Ingress Matrix (Week 1 Foundation)",
            "subtitle": "Why TuniSkill-DID Leverages REST + GraphQL DataLoader + Binary gRPC",
            "bullets": [
                "REST API (/api/v1/): Standardized CRUD, registration, submission verification, and webhook ingestion.",
                "Strawberry GraphQL (/graphql/): Deep hierarchical queries (Cohort -> Submissions -> Audits -> VCs) with DataLoader batching.",
                "Binary gRPC (:50051): High-frequency telemetry stream (<4ms latency) for continuous commit activity and AST complexity metrics.",
                "Architectural Justification: High-frequency telemetry demands binary gRPC, audit dashboards require flexible GraphQL, and partner integrations rely on REST.",
            ],
            "bg": COLOR_WHITE,
        },
        {
            "title": "4. Granular RBAC & Custom SimpleJWT Auth",
            "subtitle": "4 Stakeholder Roles Enforcing Principle of Least Privilege",
            "bullets": [
                "STUDENT: Registers, submits GitHub repository, streams telemetry, and receives W3C Verifiable Credentials.",
                "MENTOR_AUDITOR: Reviews automated audit findings, validates capstone projects, and signs credentials.",
                "ENTERPRISE_RECRUITER: Searches verified talent by skill standards (Django 6, GraphQL, gRPC, Solidity).",
                "AGENT_SERVICE: Autonomous background worker executing AST analysis, anomaly checks, and metric ingestion.",
                "JWT Payload Claims: Tokens embed `role`, `university_or_company`, `governorate`, `did_identifier`, and `wallet_address`.",
            ],
            "bg": COLOR_WHITE,
        },
        {
            "title": "5. Strawberry GraphQL & Zero N+1 DataLoader",
            "subtitle": "High-Efficiency Batch DataLoaders Injected in Request Context",
            "bullets": [
                "The N+1 Problem: Querying 8 cohorts with their submissions traditionally triggers 1 + 8 + 8N individual SQL queries.",
                "Our Solution: `BatchCohortSubmissionsLoader` pre-fetches all submissions for all requested cohorts in 1 single SQL query.",
                "Context Injection: `get_graphql_context` provides `submission_loader`, `audit_loader`, and `credential_loader` directly in `info.context`.",
                "Performance Benchmark: Resolves 8 cohorts with nested student profiles and audit verdicts in < 25 ms.",
            ],
            "bg": COLOR_WHITE,
        },
        {
            "title": "6. High-Frequency gRPC Telemetry Service",
            "subtitle": "Proto3 Bidirectional Streaming on Port 50051 with Code Complexity Alerts",
            "bullets": [
                "Protobuf Contract (`protos/tunisovereign.proto`): Defines `SkillTelemetryPacket` and `IngestAck`.",
                "Continuous Code Telemetry: Streams cyclomatic complexity, test coverage percentage, and commit velocity.",
                "Automated Anomaly Gate: Flags submissions exceeding cyclomatic complexity threshold (> 25.0) or low maintainability.",
                "Python Ingestion Simulator: Features a real gRPC client streaming telemetry batches to `localhost:50051`.",
            ],
            "bg": COLOR_WHITE,
        },
        {
            "title": "7. Autonomous Skills-Mismatch Auditor Agent",
            "subtitle": "AST-Based Code Analysis Benchmarked Against National Standards",
            "bullets": [
                "Skill Standard Taxonomy: Weighted competencies (Django 6 Architecture, GraphQL DataLoader, gRPC, W3C DID, Swarms).",
                "Automated Evaluation: Verifies imports, models, protocol handlers, test coverage, and documentation.",
                "Audit Finding Verdict: Emits `COMPLIANT` (score >= 80%) or `MISMATCH_DETECTED` with targeted curriculum recommendations.",
                "Plagiarism & Risk Engine: Validates repository uniqueness and commit history integrity.",
            ],
            "bg": COLOR_WHITE,
        },
        {
            "title": "8. W3C Verifiable Credentials & On-Chain Settlement",
            "subtitle": "Cryptographic Proofs with Decentralized Identifiers (DIDs)",
            "bullets": [
                "Decentralized Identifiers: Every graduate receives a sovereign identity (`did:tunis:student:isg:2026:001`).",
                "W3C Standard Compliance: Generates signed JWT credential receipts with cryptographic SHA-256 hashes.",
                "On-Chain Anchoring: Receipts are anchored on EVM blockchain with transaction hash, block number, and issuer DID.",
                "Zero Fraud: Employers can verify candidate credentials instantly without contacting university registrars.",
            ],
            "bg": COLOR_WHITE,
        },
        {
            "title": "9. Streamlit Command Center & Geospatial Cockpit",
            "subtitle": "Real-Time Monitoring of Tunisian University Cohorts & Skill Ecosystem",
            "bullets": [
                "Interactive University Map: Built with OpenStreetMap (100% free, zero API key, no watermark) across all governorates.",
                "Skills Radar Chart: Benchmarks student capstone competencies against real Tunisian industry demand.",
                "Live Repository Auditor: Interactive audit simulator analyzing student GitHub repositories in real time.",
                "W3C Credential Explorer: Public verification interface displaying DID subjects, JWT hashes, and block numbers.",
            ],
            "bg": COLOR_WHITE,
        },
        {
            "title": "10. Comprehensive E2E Test Suite & Quality Gates",
            "subtitle": "100% Passing Automated Tests Covering All Architectural Layers",
            "bullets": [
                "test_01: StakeholderUser 4 roles & SimpleJWT custom claims verification.",
                "test_02: User registration endpoint (`POST /api/auth/register/`) with password hashing.",
                "test_03: Granular role-based permissions (`IsStudent`, `IsMentorAuditor`, `IsEnterpriseRecruiter`, `IsNationalAdmin`).",
                "test_04: ProjectSubmission custom serializer validation (GitHub repository URL & 40-character commit hash).",
                "test_05: Strawberry GraphQL query with DataLoader batching (Zero N+1 SQL queries).",
                "test_06: gRPC telemetry packet serialization and complexity threshold detection.",
                "test_07: W3C Verifiable Credential integrity and on-chain verification status.",
            ],
            "bg": COLOR_WHITE,
        },
        {
            "title": "11. Week 1 Alignment Checklist (Bayoudhi Review)",
            "subtitle": "10 / 10 Evaluation Criteria Satisfied for Track 06 TuniSkill-DID",
            "bullets": [
                "✅ Django 6 + PostgreSQL/Redis configured via docker-compose with SQLite dev fallback.",
                "✅ All Track 06 models implemented (Cohort, Submission, SkillStandard, AuditFinding, VCReceipt).",
                "✅ 4 Track 06 stakeholder roles active in RBAC.",
                "✅ UML Class & Sequence diagrams delivered in GitHub repository.",
                "✅ POST /api/auth/register/ with PBKDF2 hashing & JWT generation.",
                "✅ Secrets isolated in .env loaded via python-dotenv.",
                "✅ Strawberry GraphQL with DataLoader wired in info.context.",
                "✅ gRPC server and simulator streaming skills telemetry.",
            ],
            "bg": COLOR_WHITE,
        },
        {
            "title": "12. Conclusion & Roadmap for Weeks 2–4",
            "subtitle": "Transforming Tunisian Tech Education into a Globally Verifiable Talent Ecosystem",
            "bullets": [
                "Week 1 Achieved: Solid multi-protocol foundation (REST, GraphQL DataLoader, gRPC, Auth).",
                "Week 2 Target: Deep AST & Static Code Analysis with LangGraph multi-agent swarm.",
                "Week 3 Target: FastMCP integration with recruiter search tools & talent matching algorithms.",
                "Week 4 Target: Multi-chain EVM deployment & live university pilot with 3ème BIS students at ISG Tunis.",
                "ISG Tunis DS2 Capstone 2026–2027 · Coordinator: Chaouki Bayoudhi",
            ],
            "bg": COLOR_DARK,
        },
    ]

    for data in slides_data:
        blank_slide_layout = prs.slide_layouts[6]
        slide = prs.slides.add_slide(blank_slide_layout)

        # Background color
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = data["bg"]

        is_dark = data["bg"] == COLOR_DARK

        if data.get("is_title"):
            # Title slide
            tx_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.3), Inches(4.5))
            tf = tx_box.text_frame
            tf.word_wrap = True

            p_title = tf.paragraphs[0]
            p_title.text = data["title"]
            p_title.font.name = "Arial"
            p_title.font.size = Pt(44)
            p_title.font.bold = True
            p_title.font.color.rgb = COLOR_RED
            p_title.alignment = PP_ALIGN.CENTER

            p_sub = tf.add_paragraph()
            p_sub.text = "\n" + data["subtitle"]
            p_sub.font.name = "Arial"
            p_sub.font.size = Pt(20)
            p_sub.font.color.rgb = COLOR_WHITE
            p_sub.alignment = PP_ALIGN.CENTER
        else:
            # Header
            header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.7), Inches(1.3))
            htf = header_box.text_frame
            htf.word_wrap = True

            hp = htf.paragraphs[0]
            hp.text = data["title"]
            hp.font.name = "Arial"
            hp.font.size = Pt(26)
            hp.font.bold = True
            hp.font.color.rgb = COLOR_RED if not is_dark else COLOR_WHITE

            if data.get("subtitle"):
                sp = htf.add_paragraph()
                sp.text = data["subtitle"]
                sp.font.name = "Arial"
                sp.font.size = Pt(14)
                sp.font.color.rgb = COLOR_GRAY if not is_dark else COLOR_RED

            # Body Bullets
            body_box = slide.shapes.add_textbox(Inches(0.8), Inches(2.0), Inches(11.7), Inches(4.8))
            btf = body_box.text_frame
            btf.word_wrap = True

            for i, bullet in enumerate(data.get("bullets", [])):
                p = btf.paragraphs[0] if i == 0 else btf.add_paragraph()
                p.text = f"•  {bullet}"
                p.font.name = "Arial"
                p.font.size = Pt(17)
                p.font.color.rgb = COLOR_DARK if not is_dark else COLOR_LIGHT
                p.space_after = Pt(14)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    prs.save(output_path)
    print(f"Successfully generated defense presentation at: {output_path}")


if __name__ == "__main__":
    build_defense_presentation()
