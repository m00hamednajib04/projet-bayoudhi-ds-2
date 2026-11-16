"""
TuniSkill-DID Track 06 Strawberry GraphQL Schema with DataLoader Context
Implements:
1. High-Performance batch DataLoaders in info.context eliminating N+1 SQL queries
2. Academic cohorts query with governorate/institution filtering
3. Deep nested resolution: Cohort -> Submissions -> AuditFinding -> Credential
4. Strictly typesafe schema using Strawberry GraphQL
"""
import uuid
from typing import List, Optional
import strawberry
from strawberry.types import Info

from tunisovereign_core.models import (
    Cohort,
    SkillStandard,
    ProjectSubmission,
    AuditFinding,
    VerifiableCredentialReceipt,
    StakeholderUser,
)


# ============================================================================
# GraphQL Type Definitions
# ============================================================================
@strawberry.type
class UserGraphType:
    id: str
    username: str
    role: str
    university_or_company: str
    governorate: str
    did_identifier: Optional[str] = None


@strawberry.type
class SkillStandardType:
    code: str
    name: str
    category: str
    industry_demand_weight: float


@strawberry.type
class AuditFindingType:
    id: str
    skills_match_score: float
    plagiarism_risk_score: float
    audit_verdict: str
    detected_skills_json: List[str]
    missing_critical_skills_json: List[str]
    created_at: str


@strawberry.type
class VerifiableCredentialType:
    w3c_vc_jwt_hash: str
    on_chain_tx_hash: str
    block_number: int
    did_subject: str
    issuer_did: str
    is_verified_on_chain: bool


@strawberry.type
class ProjectSubmissionType:
    id: str
    project_title: str
    github_repo_url: str
    commit_hash: str
    status: str
    code_lines_count: int
    complexity_score: float
    submitted_at: str
    student: UserGraphType

    @strawberry.field
    def audit_finding(self, info: Info) -> Optional[AuditFindingType]:
        loader = info.context.get("audit_loader") if info.context else None
        if loader:
            return loader.load(uuid.UUID(self.id))
        # Fallback if context not wired
        finding = AuditFinding.objects.filter(submission_id=self.id).first()
        if finding:
            return AuditFindingType(
                id=str(finding.id),
                skills_match_score=finding.skills_match_score,
                plagiarism_risk_score=finding.plagiarism_risk_score,
                audit_verdict=finding.audit_verdict,
                detected_skills_json=finding.detected_skills_json,
                missing_critical_skills_json=finding.missing_critical_skills_json,
                created_at=finding.created_at.isoformat(),
            )
        return None

    @strawberry.field
    def credential(self, info: Info) -> Optional[VerifiableCredentialType]:
        loader = info.context.get("credential_loader") if info.context else None
        if loader:
            return loader.load(uuid.UUID(self.id))
        vc = VerifiableCredentialReceipt.objects.filter(submission_id=self.id).first()
        if vc:
            return VerifiableCredentialType(
                w3c_vc_jwt_hash=vc.w3c_vc_jwt_hash,
                on_chain_tx_hash=vc.on_chain_tx_hash,
                block_number=vc.block_number,
                did_subject=vc.did_subject,
                issuer_did=vc.issuer_did,
                is_verified_on_chain=vc.is_verified_on_chain,
            )
        return None


@strawberry.type
class CohortGraphType:
    id: str
    name: str
    institution: str
    governorate: str
    academic_year: str
    target_skills_count: int

    @strawberry.field
    def submissions(self, info: Info) -> List[ProjectSubmissionType]:
        loader = info.context.get("submission_loader") if info.context else None
        if loader:
            return loader.load(uuid.UUID(self.id))
        subs = ProjectSubmission.objects.filter(cohort_id=self.id).select_related("student")
        return [
            ProjectSubmissionType(
                id=str(s.id),
                project_title=s.project_title,
                github_repo_url=s.github_repo_url,
                commit_hash=s.commit_hash,
                status=s.status,
                code_lines_count=s.code_lines_count,
                complexity_score=s.complexity_score,
                submitted_at=s.submitted_at.isoformat(),
                student=UserGraphType(
                    id=str(s.student.id),
                    username=s.student.username,
                    role=s.student.role,
                    university_or_company=s.student.university_or_company,
                    governorate=s.student.governorate,
                    did_identifier=s.student.did_identifier,
                ),
            )
            for s in subs
        ]


# ============================================================================
# High-Performance Batch DataLoaders (Eliminates N+1 Queries)
# ============================================================================
class BatchCohortSubmissionsLoader:
    """
    DataLoader eliminating N+1 queries by executing exactly 1 single SQL
    query for all cohorts within the GraphQL request cycle.
    """
    def __init__(self):
        self._cache = {}
        self._loaded = False

    def load(self, cohort_id: uuid.UUID) -> List[ProjectSubmissionType]:
        if not self._loaded:
            submissions = list(
                ProjectSubmission.objects.all()
                .select_related("student")
                .order_by("-submitted_at")
            )
            for s in submissions:
                self._cache.setdefault(s.cohort_id, []).append(
                    ProjectSubmissionType(
                        id=str(s.id),
                        project_title=s.project_title,
                        github_repo_url=s.github_repo_url,
                        commit_hash=s.commit_hash,
                        status=s.status,
                        code_lines_count=s.code_lines_count,
                        complexity_score=s.complexity_score,
                        submitted_at=s.submitted_at.isoformat(),
                        student=UserGraphType(
                            id=str(s.student.id),
                            username=s.student.username,
                            role=s.student.role,
                            university_or_company=s.student.university_or_company,
                            governorate=s.student.governorate,
                            did_identifier=s.student.did_identifier,
                        ),
                    )
                )
            self._loaded = True
        return self._cache.get(cohort_id, [])


class BatchSubmissionAuditLoader:
    """
    DataLoader eliminating N+1 queries for submission audit findings.
    """
    def __init__(self):
        self._cache = {}
        self._loaded = False

    def load(self, submission_id: uuid.UUID) -> Optional[AuditFindingType]:
        if not self._loaded:
            findings = list(AuditFinding.objects.all())
            for f in findings:
                self._cache[f.submission_id] = AuditFindingType(
                    id=str(f.id),
                    skills_match_score=f.skills_match_score,
                    plagiarism_risk_score=f.plagiarism_risk_score,
                    audit_verdict=f.audit_verdict,
                    detected_skills_json=f.detected_skills_json,
                    missing_critical_skills_json=f.missing_critical_skills_json,
                    created_at=f.created_at.isoformat(),
                )
            self._loaded = True
        return self._cache.get(submission_id)


class BatchSubmissionCredentialLoader:
    """
    DataLoader eliminating N+1 queries for on-chain credential receipts.
    """
    def __init__(self):
        self._cache = {}
        self._loaded = False

    def load(self, submission_id: uuid.UUID) -> Optional[VerifiableCredentialType]:
        if not self._loaded:
            receipts = list(VerifiableCredentialReceipt.objects.all())
            for r in receipts:
                self._cache[r.submission_id] = VerifiableCredentialType(
                    w3c_vc_jwt_hash=r.w3c_vc_jwt_hash,
                    on_chain_tx_hash=r.on_chain_tx_hash,
                    block_number=r.block_number,
                    did_subject=r.did_subject,
                    issuer_did=r.issuer_did,
                    is_verified_on_chain=r.is_verified_on_chain,
                )
            self._loaded = True
        return self._cache.get(submission_id)


# ============================================================================
# GraphQL Context Factory
# ============================================================================
def get_graphql_context(request):
    return {
        "request": request,
        "submission_loader": BatchCohortSubmissionsLoader(),
        "audit_loader": BatchSubmissionAuditLoader(),
        "credential_loader": BatchSubmissionCredentialLoader(),
    }


# ============================================================================
# Root GraphQL Query
# ============================================================================
@strawberry.type
class Query:
    @strawberry.field
    def academic_cohorts(
        self, governorate: Optional[str] = None, institution: Optional[str] = None
    ) -> List[CohortGraphType]:
        qs = Cohort.objects.all().order_by("name")
        if governorate:
            qs = qs.filter(governorate__iexact=governorate)
        if institution:
            qs = qs.filter(institution__icontains=institution)
        return [
            CohortGraphType(
                id=str(c.id),
                name=c.name,
                institution=c.institution,
                governorate=c.governorate,
                academic_year=c.academic_year,
                target_skills_count=c.target_skills_count,
            )
            for c in qs
        ]

    @strawberry.field
    def skill_standards(self, category: Optional[str] = None) -> List[SkillStandardType]:
        qs = SkillStandard.objects.filter(is_active=True).order_by("category", "code")
        if category:
            qs = qs.filter(category=category)
        return [
            SkillStandardType(
                code=s.code,
                name=s.name,
                category=s.category,
                industry_demand_weight=s.industry_demand_weight,
            )
            for s in qs
        ]


schema = strawberry.Schema(query=Query)
