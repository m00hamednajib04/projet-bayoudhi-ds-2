import os
import sys
from typing import TypedDict, List, Dict, Any

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from agent.skills.tunisovereign_skills import (
    DarjaDialectParserSkill,
    TelemetryAnomalySkill,
    ZKContractSettlementSkill,
)
from mcp_server.tunisovereign_mcp import evaluate_skills_mismatch_score

try:
    from langgraph.graph import StateGraph, END
    HAS_LANGGRAPH = True
except ImportError:
    HAS_LANGGRAPH = False


class SovereignAgentState(TypedDict):
    thread_id: str
    student_did: str
    darja_input: str
    complexity_score: float
    test_coverage_pct: float
    commit_count: float
    parsed_intent: Dict[str, Any]
    anomaly_report: Dict[str, Any]
    mcp_evaluation: Dict[str, Any]
    zk_receipt: Dict[str, Any]
    skills_trace: List[str]
    policy_correction_count: int
    final_explanation: str


def node_intake_darja(state: SovereignAgentState) -> SovereignAgentState:
    """Node 1: Parses Tunisian Darja / French student/recruiter audit request."""
    s1 = DarjaDialectParserSkill()
    intent = s1.execute(state["darja_input"])
    state["parsed_intent"] = intent
    state["skills_trace"].append(s1.skill_name)
    return state


def node_anomaly_detection(state: SovereignAgentState) -> SovereignAgentState:
    """Node 2: Evaluates Git repository complexity, test coverage, and commit cadence."""
    s2 = TelemetryAnomalySkill()
    report = s2.execute(
        complexity_score=state["complexity_score"],
        test_coverage_pct=state["test_coverage_pct"],
        commit_count=state["commit_count"],
    )
    state["anomaly_report"] = report
    state["skills_trace"].append(s2.skill_name)
    return state


def node_fastmcp_skills_audit(state: SovereignAgentState) -> SovereignAgentState:
    """Node 3: Invokes FastMCP Tool to compute evidence-backed skills-match score."""
    uni = state["parsed_intent"].get("university", "ISG Tunis")
    category = state["parsed_intent"].get("category", "SOFTWARE_ARCHITECTURE")
    claimed = state["parsed_intent"].get("claimed_score", 95.0)

    mcp_res = evaluate_skills_mismatch_score(
        university=uni,
        complexity_score=state["complexity_score"],
        test_coverage_pct=state["test_coverage_pct"],
        claimed_score=claimed,
        category=category,
    )
    state["mcp_evaluation"] = mcp_res
    state["skills_trace"].append("FastMCP::evaluate_skills_mismatch_score")
    return state


def node_policy_correction_gate(state: SovereignAgentState) -> SovereignAgentState:
    """
    Node 4: Policy Self-Correction Loop.
    If claimed score exceeds verified evidence cap, downscale to verified score and log correction.
    """
    state["policy_correction_count"] = state.get("policy_correction_count", 0) + 1
    mcp_res = dict(state["mcp_evaluation"])
    max_allowed = mcp_res["max_allowed_score"]
    claimed = mcp_res.get("claimed_score", max_allowed)

    mcp_res["approved_score"] = min(claimed, max_allowed)
    mcp_res["within_evidence_cap"] = True
    mcp_res["self_corrected"] = True
    mcp_res["original_claimed_score"] = claimed
    state["mcp_evaluation"] = mcp_res
    state["skills_trace"].append("AgentGate::PolicySelfCorrectionLoopApplied")
    return state


def node_zk_settlement(state: SovereignAgentState) -> SovereignAgentState:
    """Node 5: Zero-Knowledge Commitment & W3C Verifiable Credential Anchoring."""
    s3 = ZKContractSettlementSkill()
    uni = state["parsed_intent"].get("university", "ISG Tunis")
    ev = state["mcp_evaluation"]

    approved = ev.get("approved_score", 85.0)
    max_allowed = ev.get("max_allowed_score", 100.0)

    receipt = s3.execute(
        student_did=state["student_did"],
        university=uni,
        approved_score=approved,
        max_allowed_score=max_allowed,
        thread_id=state["thread_id"],
    )
    state["zk_receipt"] = receipt
    state["skills_trace"].append(s3.skill_name)
    return state


def node_synthesis(state: SovereignAgentState) -> SovereignAgentState:
    """Node 6: Synthesize final skills-mismatch audit report."""
    uni = state["parsed_intent"].get("university", "ISG Tunis")
    ev = state["mcp_evaluation"]
    approved = ev.get("approved_score", 85.0)
    max_allowed = ev.get("max_allowed_score", 100.0)
    verdict = ev.get("audit_verdict", "COMPLIANT")
    sev = state["anomaly_report"].get("severity", "LOW")
    zk_hash = state["zk_receipt"].get("zk_commitment_hash", "0x0")[:18]
    tx_hash = state["zk_receipt"].get("tx_hash", "0x0")[:18]

    correction_note = ""
    if state.get("policy_correction_count", 0) > 0:
        claimed = ev.get("original_claimed_score", approved)
        correction_note = f" (Self-corrected down from claimed {claimed}% to evidence cap {max_allowed}%)"

    state["final_explanation"] = (
        f"[TuniSkill-DID Agent | Thread {state['thread_id']}] "
        f"Audited {state['student_did']} ({uni}). "
        f"Code anomaly: {sev}. Verdict: {verdict}, Approved Score: {approved}% (<= {max_allowed}%){correction_note}. "
        f"Anchored W3C VC Commitment {zk_hash}... in Tx {tx_hash}..."
    )
    return state


def policy_routing_condition(state: SovereignAgentState) -> str:
    ev = state.get("mcp_evaluation", {})
    within_cap = ev.get("within_evidence_cap", True)
    iteration = state.get("policy_correction_count", 0)
    if not within_cap and iteration < 1:
        return "needs_correction"
    return "proceed_to_zk"


def build_sovereign_langgraph():
    if not HAS_LANGGRAPH:
        return None

    builder = StateGraph(SovereignAgentState)
    builder.add_node("intake", node_intake_darja)
    builder.add_node("anomaly", node_anomaly_detection)
    builder.add_node("mcp_tool", node_fastmcp_skills_audit)
    builder.add_node("policy_correction", node_policy_correction_gate)
    builder.add_node("zk_settlement", node_zk_settlement)
    builder.add_node("synthesis", node_synthesis)

    builder.set_entry_point("intake")
    builder.add_edge("intake", "anomaly")
    builder.add_edge("anomaly", "mcp_tool")
    builder.add_conditional_edges(
        "mcp_tool",
        policy_routing_condition,
        {"needs_correction": "policy_correction", "proceed_to_zk": "zk_settlement"},
    )
    builder.add_edge("policy_correction", "zk_settlement")
    builder.add_edge("zk_settlement", "synthesis")
    builder.add_edge("synthesis", END)
    return builder.compile()


COMPILED_GRAPH = build_sovereign_langgraph()


def run_sovereign_agent_loop(initial_state: SovereignAgentState) -> SovereignAgentState:
    state: SovereignAgentState = dict(initial_state)
    state["skills_trace"] = []
    state["policy_correction_count"] = 0

    if COMPILED_GRAPH is not None:
        try:
            return COMPILED_GRAPH.invoke(state)
        except Exception:
            pass

    state = node_intake_darja(state)
    state = node_anomaly_detection(state)
    state = node_fastmcp_skills_audit(state)
    if policy_routing_condition(state) == "needs_correction":
        state = node_policy_correction_gate(state)
    state = node_zk_settlement(state)
    state = node_synthesis(state)
    return state


if __name__ == "__main__":
    sample_state: SovereignAgentState = {
        "thread_id": "ds2-tuniskill-isg-001",
        "student_did": "did:tunis:student:isg:001",
        "darja_input": "Ya ostadh fi ISG Tunis ba3atht el github repo mte3i, claimed 99 pour soutenance Django w GraphQL urgent!",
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
    }
    out = run_sovereign_agent_loop(sample_state)
    print("\n=== TuniSkill-DID Agent Execution Trace ===")
    print("Skills Trace:", out["skills_trace"])
    print("Explanation:", out["final_explanation"])
    print("Approved Score:", out["mcp_evaluation"]["approved_score"], "<=", out["mcp_evaluation"]["max_allowed_score"])
