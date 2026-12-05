import hashlib
import re
from dataclasses import dataclass
from agent.skills.darja_llm_service import parse_darja_with_llm
from contracts.web3_zk_client import anchor_commitment_on_anvil


@dataclass
class DarjaDialectParserSkill:
    """
    Skill 1 (Track 06 - TuniSkill-DID): Parses Tunisian Darja / Arabizi / French messages
    from students or enterprise recruiters into structured skill-audit intents.
    """
    skill_name: str = "DarjaDialectParserSkill"

    def execute(self, raw_darja_text: str, default_university: str = "ISG Tunis") -> dict:
        llm_result = parse_darja_with_llm(raw_darja_text)
        if llm_result:
            return {
                "skill": self.skill_name,
                "detected_dialect": "ar-TN (Tunisian Darja & Arabizi via LLM)",
                "university": llm_result.get("university", default_university),
                "category": llm_result.get("category", "SOFTWARE_ARCHITECTURE"),
                "intent_type": llm_result.get("intent_type", "URGENT_SKILL_AUDIT_AND_VC_ISSUE"),
                "claimed_score": float(llm_result.get("claimed_score", 98.0)),
                "urgency_level": llm_result.get("urgency_level", "HIGH"),
                "raw_excerpt": raw_darja_text[:120],
                "source": llm_result.get("source", "Groq LLaMA-3.3 Live API"),
            }

        text_lower = raw_darja_text.lower()
        urgent_keywords = [
            "audit", "ba3atht", "b3atht", "github", "repo", "urgent", "soutenance",
            "credential", "diplome", "chheda", "verifi", "3ajel", "عاجل", "شهادة", "مشروع", "بايوضي"
        ]
        is_urgent = any(w in text_lower or w in raw_darja_text for w in urgent_keywords)

        uni = default_university
        uni_mapping = {
            "isg": "ISG Tunis",
            "esen": "ESEN Manouba",
            "ensi": "ENSI Tunis",
            "ihec": "IHEC Carthage",
            "kasserine": "ISET Kasserine",
            "iset": "ISET Kasserine",
            "esprit": "ESPRIT Tunis",
        }
        for key, mapped_uni in uni_mapping.items():
            if key in text_lower:
                uni = mapped_uni
                break

        category = "SOFTWARE_ARCHITECTURE"
        if any(k in text_lower for k in ["langgraph", "mcp", "ia", "ai", "ml", "agent"]):
            category = "AI_ENGINEERING"
        elif any(k in text_lower for k in ["zk", "blockchain", "solidity", "web3", "did"]):
            category = "BLOCKCHAIN_ZK"

        scores = re.findall(r"\b(?:100|[6-9]\d)\b", raw_darja_text)
        claimed_score = float(scores[0]) if scores else (98.0 if is_urgent else 85.0)

        return {
            "skill": self.skill_name,
            "detected_dialect": "ar-TN (Tunisian Darja & Arabizi)",
            "university": uni,
            "category": category,
            "intent_type": "URGENT_SKILL_AUDIT_AND_VC_ISSUE" if is_urgent else "ROUTINE_STATUS_QUERY",
            "claimed_score": claimed_score,
            "urgency_level": "HIGH" if is_urgent else "NORMAL",
            "raw_excerpt": raw_darja_text[:120],
        }


@dataclass
class TelemetryAnomalySkill:
    """
    Skill 2 (Track 06 - TuniSkill-DID): Evaluates student repository code telemetry
    (cyclomatic complexity, test coverage %, commit count) for quality & plagiarism anomalies.
    """
    skill_name: str = "TelemetryAnomalySkill"

    def execute(self, complexity_score: float, test_coverage_pct: float, commit_count: float) -> dict:
        is_high_complexity = complexity_score > 22.0
        is_low_coverage = test_coverage_pct < 75.0
        is_commit_spike = commit_count < 3.0 or commit_count > 60.0

        is_anomaly = is_high_complexity or is_low_coverage or is_commit_spike
        severity = (
            "CRITICAL"
            if (complexity_score > 28.0 or (is_high_complexity and is_low_coverage))
            else ("MEDIUM" if is_anomaly else "LOW")
        )

        score = round(
            max(
                0.05,
                min(
                    0.99,
                    max(0.0, (complexity_score - 12.0) / 25.0) * 0.55
                    + max(0.0, (85.0 - test_coverage_pct) / 50.0) * 0.45,
                ),
            ),
            3,
        )

        if is_high_complexity and is_low_coverage:
            diagnosis = "High cyclomatic complexity combined with insufficient automated test coverage (skills remediation advised)"
        elif is_high_complexity:
            diagnosis = "Elevated cyclomatic complexity exceeding industry clean-code threshold"
        elif is_low_coverage:
            diagnosis = "Test coverage below 75% industry compliance baseline"
        elif is_commit_spike:
            diagnosis = "Irregular commit cadence detected (monolithic dump or single-commit pattern)"
        else:
            diagnosis = "Authentic incremental engineering telemetry within industry standards"

        return {
            "skill": self.skill_name,
            "is_anomaly": is_anomaly,
            "severity": severity,
            "anomaly_confidence": score,
            "diagnosis": diagnosis,
            "metrics_snapshot": {
                "complexity_score": complexity_score,
                "test_coverage_pct": test_coverage_pct,
                "commit_count": commit_count,
            },
        }


@dataclass
class ZKContractSettlementSkill:
    """
    Skill 3 (Track 06 - TuniSkill-DID): Generates a privacy-preserving ZK salted commitment
    for a student W3C Verifiable Credential and anchors it via Web3.py.
    """
    skill_name: str = "ZKContractSettlementSkill"

    def execute(
        self,
        student_did: str,
        university: str,
        approved_score: float,
        max_allowed_score: float,
        thread_id: str,
    ) -> dict:
        assert approved_score <= max_allowed_score, (
            f"ZK Range Constraint Violated: approved_score ({approved_score}) > max_allowed_score ({max_allowed_score})"
        )
        return anchor_commitment_on_anvil(
            student_did=student_did,
            university=university,
            agent_thread_id=thread_id,
            approved_score=approved_score,
            max_allowed_score=max_allowed_score,
        )
