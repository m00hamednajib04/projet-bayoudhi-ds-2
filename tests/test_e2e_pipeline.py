"""
TuniSovereign-AI Comprehensive End-to-End Test Suite
Tests all 6 architectural layers:
1. Django REST Framework & SimpleJWT Custom Claims
2. Strawberry GraphQL Query & DataLoader
3. Machine Learning IsolationForest Anomaly Engine
4. Stateful LangGraph Agent Swarm & Policy Self-Correction Loop
5. FastMCP Tools & Governorates Policies
6. Web3 ZK Range Commitment Prover
"""
import os
import sys
import pytest

# Ensure workspace and backend are in sys.path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKEND_DIR = os.path.join(PROJECT_ROOT, "backend")
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "tunisovereign_project.settings")

import django
django.setup()

from tunisovereign_core.models import (
    StakeholderUser,
    CooperativeUnit,
    ResourceNodePlot,
    TelemetryReading,
)
from tunisovereign_core.api_rest import SovereignTokenObtainPairSerializer
from tunisovereign_core.schema_graphql import schema
from tunisovereign_core.ml_anomaly import TunisianTelemetryAnomalyEngine
from agent.langgraph_agent import run_sovereign_agent_loop, SovereignAgentState
from agent.skills.tunisovereign_skills import (
    DarjaDialectParserSkill,
    TelemetryAnomalySkill,
    ZKContractSettlementSkill,
)
from mcp_server.tunisovereign_mcp import calculate_sovereign_quota_allocation, get_governorate_quota_policy
from contracts.web3_zk_client import build_zk_salted_commitment, anchor_commitment_on_anvil


class TestTuniSovereignE2E:

    def test_01_django_rbac_and_jwt_claims(self):
        """Verifies custom SimpleJWT claims (role, governorate, wallet_address)."""
        user, _ = StakeholderUser.objects.get_or_create(
            username="test_kasserine_farmer",
            defaults={
                "role": StakeholderUser.Role.COOP_MEMBER,
                "governorate": "Kasserine",
                "wallet_address": "0x1234567890123456789012345678901234567890",
                "preferred_dialect": "ar-TN",
            },
        )
        token = SovereignTokenObtainPairSerializer.get_token(user)
        assert token["role"] == "COOP_MEMBER"
        assert token["governorate"] == "Kasserine"
        assert token["wallet_address"] == "0x1234567890123456789012345678901234567890"

    def test_02_strawberry_graphql_schema(self):
        """Verifies Strawberry GraphQL query executes with zero errors."""
        query = """
        query {
            governorateCooperatives(governorate: "Kasserine") {
                name
                governorate
                dailyQuotaLimit
            }
        }
        """
        result = schema.execute_sync(query)
        assert result.errors is None
        data = result.data.get("governorateCooperatives", [])
        assert len(data) >= 1
        assert data[0]["governorate"] == "Kasserine"

    def test_03_ml_anomaly_engine_benchmark(self):
        """Verifies IsolationForest achieves high precision, recall and F1 >= 0.85."""
        engine = TunisianTelemetryAnomalyEngine(random_state=42)
        metrics = engine.fit_and_evaluate_synthetic_benchmark(n_samples=500)
        assert metrics["precision"] >= 0.85
        assert metrics["recall"] >= 0.85
        assert metrics["f1_score"] >= 0.85

    def test_04_darja_nlp_skill(self):
        """Verifies Darja NLP parses agricultural distress and governorate."""
        skill = DarjaDialectParserSkill()
        res = skill.execute("Ya khouya fi Kasserine el sonda chahat wel skhana 39!")
        assert res["governorate"] == "Kasserine"
        assert res["intent_type"] == "URGENT_QUOTA_AND_ANOMALY_CHECK"
        assert res["requested_units"] == 3200.0

    def test_05_fastmcp_quota_policy_and_tool(self):
        """Verifies FastMCP resource policy and deterministic tool allocation."""
        policy = get_governorate_quota_policy("Kasserine")
        assert policy["max_daily_quota"] == 4200.0

        alloc = calculate_sovereign_quota_allocation(
            governorate="Kasserine",
            current_metric_value=25.0,  # Below critical threshold
            ambient_temp_c=36.0,
            requested_units=2000.0,
        )
        assert alloc["within_quota"] is True
        assert alloc["approved_units"] <= 4200.0

    def test_06_langgraph_policy_self_correction_loop(self):
        """
        Crucial Section 4 Test:
        Verifies that requesting 7,000L triggers the LangGraph policy self-correction
        node, downscaling the approved amount to <= 4,200L.
        """
        state_in: SovereignAgentState = {
            "thread_id": "test-breach-thread",
            "node_code": "KAS-SBEITLA-PLOT-04",
            "darja_input": "A3tini 7000 litra maa urgent fi Kasserine!",
            "moisture_pct": 20.0,
            "temp_c": 40.0,
            "flow_l_min": 190.0,
            "parsed_intent": {},
            "anomaly_report": {},
            "mcp_allocation": {},
            "zk_receipt": {},
            "skills_trace": [],
            "policy_correction_count": 0,
            "final_explanation": "",
        }
        res = run_sovereign_agent_loop(state_in)
        assert "AgentGate::PolicySelfCorrectionLoopApplied" in res["skills_trace"]
        assert res["mcp_allocation"]["approved_units"] <= 4200.0
        assert res["zk_receipt"]["public_inputs"]["quota_compliance_verified"] is True

    def test_07_zero_knowledge_salted_witness_commitment(self):
        """Verifies ZK salted commitment generation and constraint check."""
        # Valid proof (approved <= quota)
        commitment = build_zk_salted_commitment("KAS-PLOT-04", 3200.0, 4200.0)
        assert commitment.startswith("0x")
        assert len(commitment) == 66

        # Violated proof (approved > quota) must raise ValueError
        with pytest.raises(ValueError):
            build_zk_salted_commitment("KAS-PLOT-04", 4500.0, 4200.0)


if __name__ == "__main__":
    pytest.main(["-v", __file__])

