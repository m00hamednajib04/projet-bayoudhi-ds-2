import os
import sys
from typing import TypedDict, List, Dict, Any

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from agent.skills.tunisovereign_skills import (
    DarjaDialectParserSkill,
    TelemetryAnomalySkill,
    ZKContractSettlementSkill,
)
from mcp_server.tunisovereign_mcp import calculate_sovereign_quota_allocation

try:
    from langgraph.graph import StateGraph, END
    HAS_LANGGRAPH = True
except ImportError:
    HAS_LANGGRAPH = False


class SovereignAgentState(TypedDict):
    thread_id: str
    node_code: str
    darja_input: str
    moisture_pct: float
    temp_c: float
    flow_l_min: float
    parsed_intent: Dict[str, Any]
    anomaly_report: Dict[str, Any]
    mcp_allocation: Dict[str, Any]
    zk_receipt: Dict[str, Any]
    skills_trace: List[str]
    policy_correction_count: int
    final_explanation: str


# ============================================================================
# LangGraph Node Functions
# ============================================================================

def node_intake_darja(state: SovereignAgentState) -> SovereignAgentState:
    """Node 1: Parses Tunisian Darja text/voice into governorate & requested units."""
    s1 = DarjaDialectParserSkill()
    intent = s1.execute(state["darja_input"])
    state["parsed_intent"] = intent
    state["skills_trace"].append(s1.skill_name)
    return state


def node_anomaly_detection(state: SovereignAgentState) -> SovereignAgentState:
    """Node 2: Evaluates telemetry metrics via ML rules & IsolationForest."""
    s2 = TelemetryAnomalySkill()
    report = s2.execute(
        moisture_pct=state["moisture_pct"],
        temp_c=state["temp_c"],
        flow_l_min=state["flow_l_min"],
    )
    state["anomaly_report"] = report
    state["skills_trace"].append(s2.skill_name)
    return state


def node_fastmcp_allocation(state: SovereignAgentState) -> SovereignAgentState:
    """Node 3: Invokes FastMCP Tool to calculate policy-compliant allocation."""
    gov = state["parsed_intent"].get("governorate", "Kasserine")
    req_units = state["parsed_intent"].get("requested_units", 3200.0)

    mcp_res = calculate_sovereign_quota_allocation(
        governorate=gov,
        current_metric_value=state["moisture_pct"],
        ambient_temp_c=state["temp_c"],
        requested_units=req_units,
    )
    state["mcp_allocation"] = mcp_res
    state["skills_trace"].append("FastMCP::calculate_sovereign_quota_allocation")
    return state


def node_policy_correction_gate(state: SovereignAgentState) -> SovereignAgentState:
    """
    Node 4: Policy Self-Correction Loop.
    If calculated demand exceeds max quota, automatically downscale and log corrective audit action.
    """
    state["policy_correction_count"] = state.get("policy_correction_count", 0) + 1
    mcp_res = dict(state["mcp_allocation"])
    max_quota = mcp_res["max_daily_quota"]
    demanded = mcp_res.get("calculated_demand", mcp_res.get("recommended_units", max_quota))

    # Self-correction: clamp to legal max quota
    mcp_res["approved_units"] = min(demanded, max_quota)
    mcp_res["within_quota"] = True
    mcp_res["self_corrected"] = True
    mcp_res["original_demanded_units"] = demanded
    state["mcp_allocation"] = mcp_res
    state["skills_trace"].append("AgentGate::PolicySelfCorrectionLoopApplied")
    return state


def node_zk_settlement(state: SovereignAgentState) -> SovereignAgentState:
    """Node 5: Zero-Knowledge Privacy Range Proof & Smart Contract Settlement."""
    s3 = ZKContractSettlementSkill()
    gov = state["parsed_intent"].get("governorate", "Kasserine")
    alloc = state["mcp_allocation"]

    approved_units = alloc.get("approved_units", alloc.get("recommended_units", 3200.0))
    max_quota = alloc.get("max_daily_quota", 4200.0)

    receipt = s3.execute(
        node_code=state["node_code"],
        governorate=gov,
        approved_units=approved_units,
        max_quota=max_quota,
        thread_id=state["thread_id"],
    )
    state["zk_receipt"] = receipt
    state["skills_trace"].append(s3.skill_name)
    return state


def node_synthesis(state: SovereignAgentState) -> SovereignAgentState:
    """Node 6: Synthesize final audit explanation."""
    gov = state["parsed_intent"].get("governorate", "Kasserine")
    alloc = state["mcp_allocation"]
    approved = alloc.get("approved_units", alloc.get("recommended_units", 3200.0))
    max_quota = alloc.get("max_daily_quota", 4200.0)
    sev = state["anomaly_report"].get("severity", "LOW")
    conf = state["anomaly_report"].get("anomaly_confidence", 0.85)
    zk_hash = state["zk_receipt"].get("zk_commitment_hash", "0x0")[:18]
    tx_hash = state["zk_receipt"].get("tx_hash", "0x0")[:18]

    correction_note = ""
    if state.get("policy_correction_count", 0) > 0:
        demanded = alloc.get("original_demanded_units", approved)
        correction_note = f" (Self-corrected down from {demanded}L to adhere to quota cap)"

    explanation = (
        f"[TuniSovereign-AI Agent | Thread {state['thread_id']}] "
        f"Parsed Darja request for {gov} (Node {state['node_code']}). "
        f"Anomaly status: {sev} (confidence={conf}). "
        f"MCP approved {approved} units (<= {max_quota} max quota){correction_note}. "
        f"Anchored ZK Commitment {zk_hash}... in Tx {tx_hash}..."
    )
    state["final_explanation"] = explanation
    return state


# ============================================================================
# Policy Condition Router
# ============================================================================

def policy_routing_condition(state: SovereignAgentState) -> str:
    """Evaluates whether to proceed to ZK settlement or trigger self-correction."""
    mcp_alloc = state.get("mcp_allocation", {})
    within_quota = mcp_alloc.get("within_quota", True)
    iteration = state.get("policy_correction_count", 0)

    if not within_quota and iteration < 1:
        return "needs_correction"
    return "proceed_to_zk"


# ============================================================================
# Build Stateful Graph
# ============================================================================

def build_sovereign_langgraph():
    if not HAS_LANGGRAPH:
        return None

    builder = StateGraph(SovereignAgentState)
    builder.add_node("intake", node_intake_darja)
    builder.add_node("anomaly", node_anomaly_detection)
    builder.add_node("mcp_tool", node_fastmcp_allocation)
    builder.add_node("policy_correction", node_policy_correction_gate)
    builder.add_node("zk_settlement", node_zk_settlement)
    builder.add_node("synthesis", node_synthesis)

    builder.set_entry_point("intake")
    builder.add_edge("intake", "anomaly")
    builder.add_edge("anomaly", "mcp_tool")

    builder.add_conditional_edges(
        "mcp_tool",
        policy_routing_condition,
        {
            "needs_correction": "policy_correction",
            "proceed_to_zk": "zk_settlement",
        },
    )
    builder.add_edge("policy_correction", "zk_settlement")
    builder.add_edge("zk_settlement", "synthesis")
    builder.add_edge("synthesis", END)

    return builder.compile()


COMPILED_GRAPH = build_sovereign_langgraph()


def run_sovereign_agent_loop(initial_state: SovereignAgentState) -> SovereignAgentState:
    """
    Executes the 6-step cyclic agent loop.
    Uses the compiled LangGraph StateGraph when available, or executes nodes deterministically.
    """
    state: SovereignAgentState = dict(initial_state)
    state["skills_trace"] = []
    state["policy_correction_count"] = 0

    if COMPILED_GRAPH is not None:
        try:
            return COMPILED_GRAPH.invoke(state)
        except Exception:
            pass

    # Deterministic fallback execution
    state = node_intake_darja(state)
    state = node_anomaly_detection(state)
    state = node_fastmcp_allocation(state)

    if policy_routing_condition(state) == "needs_correction":
        state = node_policy_correction_gate(state)

    state = node_zk_settlement(state)
    state = node_synthesis(state)
    return state


if __name__ == "__main__":
    sample_state: SovereignAgentState = {
        "thread_id": "ds2-kasserine-2026-001",
        "node_code": "KAS-SBEITLA-PLOT-04",
        "darja_input": "Ya khouya fi Kasserine el sonda habtet 28% wel skhana 37 darja, a3tini 5000 litra urgent!",
        "moisture_pct": 28.4,
        "temp_c": 37.2,
        "flow_l_min": 182.0,
        "parsed_intent": {},
        "anomaly_report": {},
        "mcp_allocation": {},
        "zk_receipt": {},
        "skills_trace": [],
        "policy_correction_count": 0,
        "final_explanation": "",
    }
    out = run_sovereign_agent_loop(sample_state)
    print("\n=== End-to-End Agent Execution Trace ===")
    print("Skills Trace:", out["skills_trace"])
    print("Explanation:", out["final_explanation"])
    print("Approved Units:", out["mcp_allocation"]["approved_units"], "<=", out["mcp_allocation"]["max_daily_quota"])
