"""
TuniSkill-DID (Track 06) Live Demonstration Runner (ISG Tunis DS2 Capstone)
Runs an interactive, color-coded walkthrough of the 6-layer Track 06 architecture.
"""
import os
import sys
import time

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.append(PROJECT_ROOT)
sys.path.append(os.path.join(PROJECT_ROOT, "backend"))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "tunisovereign_project.settings")

import django
django.setup()

from agent.langgraph_agent import run_sovereign_agent_loop
from backend.tunisovereign_core.services.weather_api import fetch_live_github_repo_metadata
from backend.tunisovereign_core.ml_anomaly import TunisianTelemetryAnomalyEngine


def print_step(title: str, color_code: str = "\033[94m"):
    print(f"\n{color_code}{'='*80}\033[0m")
    print(f"{color_code}▶ {title}\033[0m")
    print(f"{color_code}{'='*80}\033[0m")


def main():
    print("\n\033[91m🇹🇳 TuniSkill-DID (Track 06): Autonomous 6-Layer Skills-Mismatch Auditor Demo\033[0m")
    print("\033[90mISG Tunis · 3-BI & 3-BIS Capstone (2026–2027) · Coordinator: Chaouki Bayoudhi\033[0m")

    # 1. GitHub Live Repository Context
    print_step("Step 1: Fetching Repository Metadata (GitHub REST Boundary)", "\033[96m")
    meta = fetch_live_github_repo_metadata("https://github.com/m00hamednajib04/projet-bayoudhi-ds-2.git")
    print(f"  • Source: {meta['source']}")
    print(f"  • Repository: {meta['repo']} (Branch: {meta['default_branch']}, Lang: {meta['primary_language']})")
    time.sleep(0.5)

    # 2. Machine Learning Anomaly Engine
    print_step("Step 2: IsolationForest Code Telemetry Anomaly Benchmark", "\033[95m")
    engine = TunisianTelemetryAnomalyEngine()
    metrics = engine.fit_and_evaluate_synthetic_benchmark(500)
    print(f"  • Domain: {metrics['domain']}")
    print(f"  • Precision: {metrics['precision'] * 100:.1f}% | Recall: {metrics['recall'] * 100:.1f}% | F1-Score: {metrics['f1_score'] * 100:.1f}%")
    time.sleep(0.5)

    # 3. Tunisian Darja Input & LangGraph Cyclic Swarm
    print_step("Step 3: Ingesting Student Darja Audit Request & Running LangGraph", "\033[93m")
    darja_prompt = "Ya ostadh fi ISG Tunis ba3atht el github repo mte3i, claimed 99 pour soutenance Django w GraphQL urgent!"
    print(f"  • Student Message: \"{darja_prompt}\"")
    print(f"  • Candidate DID: did:tunis:student:isg:001 (Complexity: 14.5, Test Coverage: 89.0%, Commits: 24)")

    res = run_sovereign_agent_loop({
        "thread_id": "demo-tuniskill-001",
        "student_did": "did:tunis:student:isg:001",
        "darja_input": darja_prompt,
        "complexity_score": 14.5,
        "test_coverage_pct": 89.0,
        "commit_count": 24.0,
        "parsed_intent": {},
        "anomaly_report": {},
        "mcp_evaluation": {},
        "zk_receipt": {},
        "skills_trace": [],
        "policy_correction_count": 0,
        "final_explanation": "",
    })

    print(f"\n  \033[92m✔ Execution Pipeline Traversed:\033[0m")
    for idx, node in enumerate(res["skills_trace"], 1):
        print(f"     [{idx}] {node}")

    # 4. Self-Correction & ZK Credential Anchor
    print_step("Step 4: Policy Self-Correction & W3C Verifiable Credential Anchor", "\033[92m")
    ev = res["mcp_evaluation"]
    zk = res["zk_receipt"]
    print(f"  • Claimed Score: {ev.get('original_claimed_score', ev['claimed_score'])}%")
    print(f"  • Verified Evidence Cap: {ev['max_allowed_score']}%")
    print(f"  • Approved Score: {ev['approved_score']}% (Verdict: {ev['audit_verdict']})")
    print(f"  • Zero-Knowledge Salted Commitment: {zk['zk_commitment_hash']}")
    print(f"  • Blockchain Tx Hash: {zk['tx_hash']}")
    print("\n\033[92m🎯 TuniSkill-DID Track 06 Live Demonstration Succeeded!\033[0m\n")


if __name__ == "__main__":
    main()
