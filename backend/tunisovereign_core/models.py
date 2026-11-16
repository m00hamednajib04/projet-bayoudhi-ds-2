from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid


# ============================================================================
# 1. Stakeholder User with 4 Track 06 RBAC Roles
# ============================================================================
class StakeholderUser(AbstractUser):
    class Role(models.TextChoices):
        STUDENT = "STUDENT", "Student / Graduate / Learner"
        MENTOR_AUDITOR = "MENTOR_AUDITOR", "University Professor / Skills Auditor"
        ENTERPRISE_RECRUITER = "ENTERPRISE_RECRUITER", "Enterprise Recruiter / Industry Partner"
        AGENT_SERVICE = "AGENT_SERVICE", "Autonomous Skills Verification Agent & MCP Service"

    role = models.CharField(max_length=32, choices=Role.choices, default=Role.STUDENT)
    university_or_company = models.CharField(max_length=128, default="ISG Tunis")
    governorate = models.CharField(max_length=64, db_index=True, default="Tunis")
    wallet_address = models.CharField(max_length=42, blank=True, null=True)
    did_identifier = models.CharField(
        max_length=128,
        blank=True,
        null=True,
        help_text="W3C Decentralized Identifier e.g. did:tunis:isg:student:001",
    )
    preferred_dialect = models.CharField(max_length=16, default="ar-TN")

    def __str__(self):
        return f"{self.username} [{self.role}] - {self.university_or_company}"


# ============================================================================
# 2. Academic Cohort & University Department Model
# ============================================================================
class Cohort(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=128, help_text="e.g. 3-BI & 3-BIS DS2 Capstone")
    institution = models.CharField(max_length=128, default="ISG Tunis (University of Tunis)")
    governorate = models.CharField(max_length=64, db_index=True, default="Tunis")
    academic_year = models.CharField(max_length=16, default="2026-2027")
    target_skills_count = models.PositiveIntegerField(default=10)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.academic_year}) - {self.institution}"


# ============================================================================
# 3. Industry Skill Standard Model (Taxonomy)
# ============================================================================
class SkillStandard(models.Model):
    class Category(models.TextChoices):
        AI_ENGINEERING = "AI_ENGINEERING", "AI Engineering & Agentic Swarms"
        SOFTWARE_ARCHITECTURE = "SOFTWARE_ARCHITECTURE", "Software Architecture & Protocols"
        BLOCKCHAIN_ZK = "BLOCKCHAIN_ZK", "Blockchain & Zero-Knowledge Cryptography"
        DATA_INTELLIGENCE = "DATA_INTELLIGENCE", "Business Intelligence & Machine Learning"

    code = models.CharField(max_length=32, unique=True, help_text="e.g. SKILL-DJANGO6-ARCH")
    name = models.CharField(max_length=128)
    category = models.CharField(max_length=32, choices=Category.choices)
    industry_demand_weight = models.FloatField(default=1.0, help_text="0.1 to 1.0 weight")
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"[{self.code}] {self.name} ({self.category})"


# ============================================================================
# 4. Student Project Submission Model
# ============================================================================
class ProjectSubmission(models.Model):
    class Status(models.TextChoices):
        SUBMITTED = "SUBMITTED", "Submitted & Awaiting Audit"
        IN_AUDIT = "IN_AUDIT", "Autonomous LangGraph Audit In Progress"
        SKILLS_VERIFIED = "SKILLS_VERIFIED", "Skills Verified & Credential Anchorable"
        REMEDIATION_REQUIRED = "REMEDIATION_REQUIRED", "Skills Mismatch Remediation Required"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    cohort = models.ForeignKey(Cohort, on_delete=models.CASCADE, related_name="submissions")
    student = models.ForeignKey(StakeholderUser, on_delete=models.CASCADE, related_name="submissions")
    project_title = models.CharField(max_length=160, default="TuniSkill-DID: Autonomous Skills Auditor")
    github_repo_url = models.URLField(max_length=255)
    commit_hash = models.CharField(max_length=64)
    submitted_at = models.DateTimeField(auto_now_add=True, db_index=True)
    status = models.CharField(max_length=32, choices=Status.choices, default=Status.SUBMITTED)
    code_lines_count = models.PositiveIntegerField(default=1500)
    complexity_score = models.FloatField(default=0.85)

    def __str__(self):
        return f"{self.project_title} - {self.student.username} ({self.status})"


# ============================================================================
# 5. Skills-Mismatch Audit Finding Model
# ============================================================================
class AuditFinding(models.Model):
    class Verdict(models.TextChoices):
        COMPLIANT = "COMPLIANT", "Skills Match Industry Standards"
        MISMATCH_DETECTED = "MISMATCH_DETECTED", "Curriculum-to-Industry Mismatch Detected"

    submission = models.ForeignKey(ProjectSubmission, on_delete=models.CASCADE, related_name="audit_findings")
    auditor_agent = models.ForeignKey(StakeholderUser, on_delete=models.CASCADE, related_name="audits_conducted")
    detected_skills_json = models.JSONField(default=list, help_text="List of skills successfully detected")
    missing_critical_skills_json = models.JSONField(default=list, help_text="Critical industry skill gaps")
    skills_match_score = models.FloatField(help_text="Percentage match (0.0 to 100.0%)")
    plagiarism_risk_score = models.FloatField(default=0.02, help_text="0.00 to 1.00 risk level")
    audit_verdict = models.CharField(max_length=32, choices=Verdict.choices, default=Verdict.COMPLIANT)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Audit for {self.submission.project_title}: {self.skills_match_score}% match ({self.audit_verdict})"


# ============================================================================
# 6. W3C Verifiable Credential Receipt Model (On-Chain Settlement)
# ============================================================================
class VerifiableCredentialReceipt(models.Model):
    submission = models.OneToOneField(ProjectSubmission, on_delete=models.CASCADE, related_name="vc_receipt")
    student = models.ForeignKey(StakeholderUser, on_delete=models.CASCADE, related_name="credentials")
    did_subject = models.CharField(max_length=128)
    issuer_did = models.CharField(max_length=128, default="did:tunis:isg:dean-office")
    w3c_vc_jwt_hash = models.CharField(max_length=66, unique=True)
    on_chain_tx_hash = models.CharField(max_length=66, unique=True)
    block_number = models.PositiveIntegerField()
    network_name = models.CharField(max_length=32, default="Foundry-Anvil-Local (ChainID 31337)")
    is_verified_on_chain = models.BooleanField(default=True)
    issued_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"VC for {self.student.username} [Tx: {self.on_chain_tx_hash[:12]}...]"


# ============================================================================
# 7. Telemetry & Commit Reading Model (gRPC High-Frequency Stream)
# ============================================================================
class SkillTelemetryReading(models.Model):
    class MetricType(models.TextChoices):
        COMMIT_ACTIVITY = "COMMIT_ACTIVITY", "Commit Frequency & Diff Volume"
        CODE_COMPLEXITY = "CODE_COMPLEXITY", "Cyclomatic Complexity Score"
        TEST_COVERAGE = "TEST_COVERAGE", "Automated Test Coverage (%)"
        SKILL_INVOCATION = "SKILL_INVOCATION", "Protocol & Library Invocations"

    submission = models.ForeignKey(ProjectSubmission, on_delete=models.CASCADE, related_name="telemetry_readings")
    timestamp = models.DateTimeField(db_index=True)
    metric_type = models.CharField(max_length=32, choices=MetricType.choices)
    value = models.FloatField()
    ingestion_protocol = models.CharField(max_length=16, default="gRPC")

    class Meta:
        indexes = [models.Index(fields=["submission", "metric_type", "-timestamp"])]
