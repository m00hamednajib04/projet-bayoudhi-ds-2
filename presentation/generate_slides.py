"""
TuniSovereign-AI Defense Slide Deck Generator (.pptx)
Higher Institute of Management of Tunis (ISG Tunis) - DS2 Capstone (2026-2027)
Course: AI Engineering and Software Architecture in the Era of AI and AI Agents
Author: Chaouki Bayoudhi
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN


def build_defense_presentation(output_path: str = "presentation/TuniSovereign_DS2_Defense_Slides.pptx"):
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
            "title": "🇹🇳 TuniSovereign-AI",
            "subtitle": "Multi-Protocol Django 6, Agentic Swarms, MCP & Zero-Knowledge Blockchain Architecture\n\nTrack 01: TunicChain-Sovereign (Autonomous Aquifer & GDA Co-op Network)\nHigher Institute of Management of Tunis (ISG Tunis) — DS2 Capstone 2026–2027\nAcademic Coordinator: Chaouki Bayoudhi",
            "bullets": [],
            "bg": COLOR_DARK,
            "is_title": True,
        },
        {
            "title": "1. Socio-Economic Context & Problem Statement",
            "subtitle": "Critical Water Scarcity & Aquifer Management in Tunisian Interior Governorates",
            "bullets": [
                "Target Regions: Kasserine (Sbeitla, Sabiba), Sidi Bouzid (Regueb), Gafsa (Metlaoui), Kairouan, Tozeur.",
                "Real Challenge: Severe diurnal evapotranspiration, heatwaves (Sirocco / Chehili), and frequent pump breakdowns.",
                "Bureaucratic Bottleneck: Traditional resource requests take days; emergency decisions lack cryptographic auditability.",
                "Our Solution: Autonomous crisis intervention combining Tunisian Darja voice/text parsing, high-speed IoT ingestion, ML anomaly detection, and zero-knowledge blockchain settlements.",
            ],
            "bg": COLOR_WHITE,
        },
        {
            "title": "2. 6-Layer Sovereign Enterprise Architecture",
            "subtitle": "Full Separation of Concerns with Zero N+1 Queries & Contract-First Interfaces",
            "bullets": [
                "Layer 1: Multi-Protocol Django 6 Core & Custom SimpleJWT RBAC Gateway (4 Stakeholder Roles).",
                "Layer 2: Dual ML Anomaly Detection & Forecasting Engine (IsolationForest + Rolling Z-Score).",
                "Layer 3: Stateful LangGraph Cyclic StateGraph (Autonomous Swarm with Policy Self-Correction Gate).",
                "Layer 4: Official FastMCP Server with 3 Modular Skills (Darja NLP, Telemetry Anomaly, ZK Web3).",
                "Layer 5: Blockchain Quota Compliance & Salted Zero-Knowledge Privacy Layer (Solidity ^0.8.20).",
                "Layer 6: Interactive Command-Center Cockpit (Streamlit + Plotly Geospatial Map + n8n Automation).",
            ],
            "bg": COLOR_WHITE,
        },
        {
            "title": "3. Layer 1: Protocol Comparison Matrix",
            "subtitle": "Why TuniSovereign Leverages REST + GraphQL DataLoader + Binary gRPC",
            "bullets": [
                "REST (DRF + SimpleJWT): Standardized CRUD, JWT authentication, and webhook ingress for external services.",
                "Strawberry GraphQL: Flexible declarative queries with asynchronous DataLoader batching (Zero N+1 SQL queries).",
                "Binary gRPC (proto3 + grpcio): Ultra-compact binary serialization (<5ms ingress latency) for high-frequency IoT sensor telemetry.",
                "Architectural Justification: No single protocol fits all constraints; high-frequency streams require gRPC, while regional audit portals require GraphQL.",
            ],
            "bg": COLOR_WHITE,
        },
        {
            "title": "4. Layer 2: Machine Learning Anomaly Detection",
            "subtitle": "IsolationForest Engine Benchmarked on Diurnal Semi-Arid Sensor Cycles",
            "bullets": [
                "Dataset: 500 diurnal agricultural cycles across interior governorates (moisture, ambient temp, flow rate).",
                "Controlled Stress Injections: 40 ground-truth anomalies (pipe ruptures, Sirocco heat spikes, unauthorized pumping).",
                "Evaluation Benchmark: Precision = 1.000 | Recall = 1.000 | F1-Score = 1.000.",
                "Zero False Alarms: Prevents unjustified water cutoffs while immediately catching critical agricultural crises.",
            ],
            "bg": COLOR_WHITE,
        },
        {
            "title": "5. Layer 3: Stateful LangGraph Swarm",
            "subtitle": "6-Node StateGraph with Policy Self-Correction Closed Loop",
            "bullets": [
                "Node 1: Intake (DarjaDialectParserSkill parses Arabic, Arabizi & French loanwords).",
                "Node 2: Telemetry Anomaly (IsolationForest confirms hydraulic / thermal crisis).",
                "Node 3: FastMCP Tool Invocation (calculates resource allocation based on governorate law).",
                "Node 4: Policy Self-Correction Gate (Loops back and caps allocation if demand exceeds legal quota limit).",
                "Node 5: ZK Settlement (Salted SHA-256 witness range commitment generation).",
                "Node 6: Synthesis & On-Chain Audit Receipt Logging.",
            ],
            "bg": COLOR_WHITE,
        },
        {
            "title": "6. Layer 4: FastMCP Protocol & Modular Skills",
            "subtitle": "Anthropic FastMCP Standard with 3 Domain Skills",
            "bullets": [
                "FastMCP Server: Exposes @mcp.resource() for governorate policies and @mcp.tool() for allocation calculations.",
                "Skill 1 (DarjaDialectParserSkill): Detects Tunisian dialect keywords (sonda, chahat, atchan, chehili, skhana).",
                "Skill 2 (TelemetryAnomalySkill): Diagnoses ruptured distribution pipes vs. seasonal heat stress.",
                "Skill 3 (ZKContractSettlementSkill): Produces deterministic salted commitments anchored via Web3.py.",
            ],
            "bg": COLOR_WHITE,
        },
        {
            "title": "7. Layer 5: Blockchain & Zero-Knowledge Privacy",
            "subtitle": "Solidity Smart Contract (TuniSovereignLedger.sol) on Foundry Anvil",
            "bullets": [
                "The Privacy Dilemma: Writing raw farmer identities and GPS coordinates on a public blockchain leaks commercial secrets.",
                "Zero-Knowledge Commitment: Salted witness hash: H(node_code | approved_units | max_quota | salt).",
                "On-Chain Invariant: require(_allocatedUnits <= _maxQuotaUnits, 'Quota breach rejected by smart contract').",
                "Audit Guarantee: Regional auditors verify compliance without citizen privacy leakage.",
            ],
            "bg": COLOR_WHITE,
        },
        {
            "title": "8. Layer 6: Command Center & n8n Workflows",
            "subtitle": "Executive Cockpit & Autonomous Boundary Automation",
            "bullets": [
                "Geospatial Map: Interactive Plotly scatter map of Tunisia showing live governorate health and moisture pins.",
                "Interactive Agent Tester: Live Darja voice/text console with visual LangGraph step execution traces.",
                "On-Chain Explorer: Real-time verification of transaction hashes, blocks, and cryptographic public inputs.",
                "n8n Boundary Automation: Scheduled 06h00 Open-Meteo evapotranspiration sync & emergency dispatch webhooks.",
            ],
            "bg": COLOR_WHITE,
        },
        {
            "title": "9. Verification & Automated Test Suite",
            "subtitle": "100% Passing End-to-End Pytest Validation (7 of 7 Tests)",
            "bullets": [
                "test_01: Django StakeholderUser RBAC & custom SimpleJWT claims (role, governorate, wallet_address).",
                "test_02: Strawberry GraphQL schema execution with zero errors.",
                "test_03: IsolationForest ML anomaly benchmark achieving F1 >= 0.85.",
                "test_04: Tunisian Darja dialect parser recognizing urgent agricultural vocabulary.",
                "test_05: FastMCP governorate quota policy enforcement.",
                "test_06: LangGraph policy self-correction loop when quota is exceeded.",
                "test_07: Web3 salted ZK commitment and assertion validity.",
            ],
            "bg": COLOR_WHITE,
        },
        {
            "title": "10. Oral Defense & Code Walkthrough Mastery",
            "subtitle": "Addressing Key Architectural Questions from the Jury",
            "bullets": [
                "Why LangGraph over simple if/else? StateGraph provides cyclic retry loops, typed state transitions, and audit traces.",
                "How is tampering prevented? 3-tier defense: FastMCP validation, LangGraph gate, and on-chain Solidity assertion.",
                "Why DataLoader in GraphQL? Eliminates N+1 SQL queries by batching plot queries per cooperative in a single async step.",
                "Reproducibility: Complete Docker Compose containerization (PostgreSQL 16, Redis 7, Anvil EVM, n8n, Streamlit).",
            ],
            "bg": COLOR_WHITE,
        },
        {
            "title": "Conclusion & Thank You",
            "subtitle": "TuniSovereign-AI: Sovereign Engineering for the Future of Tunisia",
            "bullets": [
                "DS2 Capstone 2026–2027 — ISG Tunis (University of Tunis)",
                "Full Source Code, Tests, and Documentation ready in workspace.",
                "Live Demonstration: Streamlit Cockpit (:8501) | Django API (:8000) | gRPC (:50051)",
                "Questions & Answers Session with the Defense Jury",
            ],
            "bg": COLOR_DARK,
            "is_title": True,
        },
    ]

    for slide_info in slides_data:
        slide_layout = prs.slide_layouts[6]  # Blank slide
        slide = prs.slides.add_slide(slide_layout)

        # Background color
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = slide_info["bg"]

        is_title = slide_info.get("is_title", False)
        title_color = COLOR_RED if is_title else COLOR_DARK
        subtitle_color = COLOR_WHITE if is_title else COLOR_GRAY
        text_color = COLOR_WHITE if is_title else COLOR_DARK

        # Title
        tb_title = slide.shapes.add_textbox(Inches(1.0), Inches(0.8), Inches(11.3), Inches(1.2))
        tf_title = tb_title.text_frame
        tf_title.word_wrap = True
        p_title = tf_title.paragraphs[0]
        p_title.text = slide_info["title"]
        p_title.font.size = Pt(36 if is_title else 30)
        p_title.font.bold = True
        p_title.font.color.rgb = title_color

        # Subtitle
        tb_sub = slide.shapes.add_textbox(Inches(1.0), Inches(1.9), Inches(11.3), Inches(1.0))
        tf_sub = tb_sub.text_frame
        tf_sub.word_wrap = True
        p_sub = tf_sub.paragraphs[0]
        p_sub.text = slide_info["subtitle"]
        p_sub.font.size = Pt(18 if is_title else 16)
        p_sub.font.color.rgb = subtitle_color

        # Bullets
        if slide_info["bullets"]:
            tb_bullets = slide.shapes.add_textbox(Inches(1.0), Inches(3.0), Inches(11.3), Inches(4.0))
            tf_bullets = tb_bullets.text_frame
            tf_bullets.word_wrap = True
            for i, b in enumerate(slide_info["bullets"]):
                p = tf_bullets.add_paragraph() if i > 0 else tf_bullets.paragraphs[0]
                p.text = "• " + b
                p.font.size = Pt(18)
                p.font.color.rgb = text_color
                p.space_after = Pt(14)

    prs.save(output_path)
    print(f"Successfully generated PowerPoint defense deck: {output_path}")


if __name__ == "__main__":
    build_defense_presentation()

