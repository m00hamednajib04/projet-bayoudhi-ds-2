import os
import sys

try:
    from mcp.server.fastmcp import FastMCP
except ImportError:
    class FastMCP:
        """Lightweight fallback decorator shim when running outside the Docker/MCP venv."""
        def __init__(self, name: str):
            self.name = name
        def resource(self, uri: str):
            def decorator(fn):
                return fn
            return decorator
        def tool(self):
            def decorator(fn):
                return fn
            return decorator
        def prompt(self):
            def decorator(fn):
                return fn
            return decorator
        def run(self):
            print(f"[{self.name}] FastMCP Server initialized.")

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from backend.tunisovereign_core.services.weather_api import fetch_live_github_repo_metadata

mcp = FastMCP("TuniSkill-DID-MCP-Server")

INDUSTRY_SKILL_STANDARDS = {
    "AI_ENGINEERING": {
        "required_skills": ["SKILL-LANGGRAPH-SWARM", "SKILL-FASTMCP-TOOLS", "SKILL-ML-ANOMALY"],
        "min_passing_score": 80.0,
        "max_complexity_threshold": 25.0,
        "min_test_coverage_pct": 75.0,
        "partner_employers": ["InstaDeep", "Sofrecom Tunisia"],
    },
    "SOFTWARE_ARCHITECTURE": {
        "required_skills": ["SKILL-DJANGO6-ARCH", "SKILL-STRAWBERRY-DATALOADER", "SKILL-GRPC-PROTO3"],
        "min_passing_score": 82.0,
        "max_complexity_threshold": 22.0,
        "min_test_coverage_pct": 80.0,
        "partner_employers": ["Vermeg", "Telnet", "Focus Corporation"],
    },
    "BLOCKCHAIN_ZK": {
        "required_skills": ["SKILL-SOLIDITY-ZK-VERIFIER", "SKILL-W3C-DID-VC"],
        "min_passing_score": 85.0,
        "max_complexity_threshold": 20.0,
        "min_test_coverage_pct": 80.0,
        "partner_employers": ["TuniTrust", "FinTech Hub Tunis"],
    },
}


@mcp.resource("tuniskill://industry/{category}/skill-standards")
def get_industry_skill_standards(category: str) -> dict:
    """Exposes official Tunisian enterprise skill taxonomy & verification thresholds."""
    return INDUSTRY_SKILL_STANDARDS.get(
        category,
        INDUSTRY_SKILL_STANDARDS["SOFTWARE_ARCHITECTURE"],
    )


@mcp.tool()
def fetch_live_repo_audit_context(repo_url: str) -> dict:
    """FastMCP Tool: Queries GitHub REST API for live repository metadata prior to skill audit."""
    return fetch_live_github_repo_metadata(repo_url)


@mcp.tool()
def evaluate_skills_mismatch_score(
    university: str,
    complexity_score: float,
    test_coverage_pct: float = 88.0,
    claimed_score: float = 95.0,
    category: str = "SOFTWARE_ARCHITECTURE",
) -> dict:
    """
    Deterministic MCP tool evaluating whether a student submission meets Tunisian industry
    standards without exceeding verifiable evidence bounds (0..100).
    """
    std = get_industry_skill_standards(category)
    max_complexity = std["max_complexity_threshold"]
    min_cov = std["min_test_coverage_pct"]
    min_pass = std["min_passing_score"]

    complexity_penalty = max(0.0, (complexity_score - max_complexity) * 2.0)
    coverage_bonus = min(15.0, max(0.0, (test_coverage_pct - 60.0) * 0.4))
    verified_score = round(max(0.0, min(100.0, 82.0 + coverage_bonus - complexity_penalty)), 2)

    within_evidence_cap = claimed_score <= verified_score
    approved_score = min(claimed_score, verified_score)
    audit_verdict = (
        "COMPLIANT"
        if (approved_score >= min_pass and test_coverage_pct >= min_cov and complexity_score <= max_complexity)
        else "MISMATCH_DETECTED"
    )

    return {
        "university": university,
        "category": category,
        "required_skills": std["required_skills"],
        "claimed_score": claimed_score,
        "verified_score": verified_score,
        "approved_score": approved_score,
        "max_allowed_score": verified_score,
        "min_passing_score": min_pass,
        "within_evidence_cap": within_evidence_cap,
        "audit_verdict": audit_verdict,
        "partner_employers": std["partner_employers"],
    }


@mcp.prompt()
def tuniskill_auditor_system_prompt(track_name: str, institution: str) -> str:
    """Standardized system prompt template for the TuniSkill-DID LangGraph auditor."""
    return (
        f"You are the autonomous TuniSkill-DID skills auditor for {track_name} at {institution}, Tunisia. "
        "Verify code telemetry anomalies via ML, inspect GitHub repository context via MCP tools, "
        "enforce industry standards, and anchor W3C Verifiable Credentials on-chain."
    )


if __name__ == "__main__":
    mcp.run()
