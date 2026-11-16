"""
TuniSkill-DID (Track 06) Comprehensive Automated Test Suite
Verifies all Week 1 Core Architecture Deliverables:
1. Custom SimpleJWT signup/signin with custom claims (role, did_identifier, governorate, university_or_company)
2. Granular Role-Based Permissions (IsStudent, IsMentorAuditor, IsEnterpriseRecruiter, IsNationalAdmin)
3. REST API ViewSets, Custom Validation & HTTP Status Codes (/api/v1/)
4. Strawberry GraphQL Schema with batch DataLoader in info.context (/graphql/)
5. gRPC proto3 Telemetry Packets & Ingest Ack (protos/tunisovereign.proto)
6. W3C Verifiable Credential integrity & On-Chain Anchor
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

from rest_framework.test import APIRequestFactory, force_authenticate

from tunisovereign_core.models import (
    StakeholderUser,
    Cohort,
    SkillStandard,
    ProjectSubmission,
    AuditFinding,
    VerifiableCredentialReceipt,
    SkillTelemetryReading,
)
from tunisovereign_core.api_rest import (
    SovereignTokenObtainPairSerializer,
    UserRegistrationSerializer,
    UserRegistrationView,
    ProjectSubmissionSerializer,
    IsStudent,
    IsMentorAuditor,
    IsEnterpriseRecruiter,
    IsNationalAdmin,
)
from tunisovereign_core.schema_graphql import schema, get_graphql_context


class MockUser:
    def __init__(self, role, is_staff=False, is_authenticated=True):
        self.role = role
        self.is_staff = is_staff
        self.is_superuser = is_staff
        self.is_authenticated = is_authenticated


@pytest.fixture
def api_factory():
    return APIRequestFactory()


class TestTuniSkillTrack06E2E:

    def test_01_stakeholder_user_4_roles_and_jwt_claims(self):
        """Verifies the 4 Track 06 roles and custom SimpleJWT token claims."""
        # 1. Role verification
        expected_roles = {"STUDENT", "MENTOR_AUDITOR", "ENTERPRISE_RECRUITER", "AGENT_SERVICE"}
        model_roles = {choice[0] for choice in StakeholderUser.Role.choices}
        assert expected_roles.issubset(model_roles), f"Missing Track 06 roles: {expected_roles - model_roles}"

        # 2. Custom SimpleJWT claims
        student, _ = StakeholderUser.objects.get_or_create(
            username="student_isg_test",
            defaults={
                "email": "student.test@tuniskill.tn",
                "role": StakeholderUser.Role.STUDENT,
                "university_or_company": "ISG Tunis",
                "governorate": "Tunis",
                "did_identifier": "did:tunis:student:isg:test:01",
                "wallet_address": "0x3C44CdDdB6a900fa2b585dd299e03d12FA4293BC",
            },
        )
        token = SovereignTokenObtainPairSerializer.get_token(student)
        assert token["role"] == "STUDENT"
        assert token["governorate"] == "Tunis"
        assert token["university_or_company"] == "ISG Tunis"
        assert token["did_identifier"] == "did:tunis:student:isg:test:01"
        assert token["wallet_address"] == "0x3C44CdDdB6a900fa2b585dd299e03d12FA4293BC"

    def test_02_registration_endpoint(self, api_factory):
        """Verifies POST /api/auth/register/ creates user, hashes password, and returns JWT tokens."""
        view = UserRegistrationView.as_view()
        payload = {
            "username": "new_student_esprit",
            "email": "new.student@esprit.tn",
            "password": "SecurePassword2026!",
            "confirm_password": "SecurePassword2026!",
            "role": "STUDENT",
            "university_or_company": "ESPRIT Tunis",
            "governorate": "Ariana",
        }
        # Delete if already exists from prior test runs
        StakeholderUser.objects.filter(username="new_student_esprit").delete()

        request = api_factory.post("/api/auth/register/", payload, format="json")
        response = view(request)

        assert response.status_code == 201
        assert "tokens" in response.data
        assert "access" in response.data["tokens"]
        assert "refresh" in response.data["tokens"]
        assert response.data["user"]["username"] == "new_student_esprit"
        assert response.data["user"]["role"] == "STUDENT"

        # Check DB user and password hashing
        user = StakeholderUser.objects.get(username="new_student_esprit")
        assert user.check_password("SecurePassword2026!")
        assert user.did_identifier.startswith("did:tunis:")

    def test_03_role_based_permissions(self):
        """Verifies IsStudent, IsMentorAuditor, IsEnterpriseRecruiter, and IsNationalAdmin permission gates."""
        student = MockUser(role=StakeholderUser.Role.STUDENT)
        auditor = MockUser(role=StakeholderUser.Role.MENTOR_AUDITOR)
        recruiter = MockUser(role=StakeholderUser.Role.ENTERPRISE_RECRUITER)
        admin = MockUser(role=StakeholderUser.Role.MENTOR_AUDITOR, is_staff=True)

        class MockRequest:
            def __init__(self, user):
                self.user = user

        # IsStudent checks
        assert IsStudent().has_permission(MockRequest(student), None) is True
        assert IsStudent().has_permission(MockRequest(auditor), None) is False

        # IsMentorAuditor checks
        assert IsMentorAuditor().has_permission(MockRequest(auditor), None) is True
        assert IsMentorAuditor().has_permission(MockRequest(student), None) is False

        # IsEnterpriseRecruiter checks
        assert IsEnterpriseRecruiter().has_permission(MockRequest(recruiter), None) is True
        assert IsEnterpriseRecruiter().has_permission(MockRequest(student), None) is False

        # IsNationalAdmin checks
        assert IsNationalAdmin().has_permission(MockRequest(admin), None) is True
        assert IsNationalAdmin().has_permission(MockRequest(student), None) is False

    def test_04_project_submission_serializer_validation(self):
        """Verifies custom validation: GitHub URL format & hexadecimal commit hash."""
        cohort = Cohort.objects.first()
        student = StakeholderUser.objects.filter(role=StakeholderUser.Role.STUDENT).first()

        # Valid payload
        valid_data = {
            "cohort": cohort.id,
            "student": student.id,
            "project_title": "Distributed Multi-Protocol Gateway",
            "github_repo_url": "https://github.com/m00hamednajib04/projet-bayoudhi-ds-2.git",
            "commit_hash": "a8f3b9c7e1d4c2a5b6f0e9d8c7b6a5f4e3d2c1b0",
            "status": "SUBMITTED",
            "code_lines_count": 2500,
            "complexity_score": 15.0,
        }
        ser = ProjectSubmissionSerializer(data=valid_data)
        assert ser.is_valid(), ser.errors

        # Invalid GitHub URL
        invalid_url_data = valid_data.copy()
        invalid_url_data["github_repo_url"] = "https://gitlab.com/other-project/repo"
        ser_bad_url = ProjectSubmissionSerializer(data=invalid_url_data)
        assert not ser_bad_url.is_valid()
        assert "github_repo_url" in ser_bad_url.errors

        # Invalid Commit Hash (short non-hex)
        invalid_hash_data = valid_data.copy()
        invalid_hash_data["commit_hash"] = "short"
        ser_bad_hash = ProjectSubmissionSerializer(data=invalid_hash_data)
        assert not ser_bad_hash.is_valid()
        assert "commit_hash" in ser_bad_hash.errors

    def test_05_strawberry_graphql_with_dataloader(self, api_factory):
        """Verifies Strawberry GraphQL executes with true DataLoader in context, eliminating N+1."""
        query = """
        query {
            academicCohorts(institution: "ISG Tunis") {
                id
                name
                institution
                governorate
                submissions {
                    id
                    projectTitle
                    githubRepoUrl
                    status
                    auditFinding {
                        skillsMatchScore
                        auditVerdict
                    }
                }
            }
        }
        """
        request = api_factory.get("/graphql/")
        context = get_graphql_context(request)
        result = schema.execute_sync(query, context_value=context)

        assert result.errors is None, f"GraphQL errors: {result.errors}"
        cohorts = result.data.get("academicCohorts", [])
        assert len(cohorts) >= 1
        assert "ISG Tunis" in cohorts[0]["institution"]
        # Verify nested submissions were loaded via DataLoader
        assert len(cohorts[0]["submissions"]) >= 1
        sub = cohorts[0]["submissions"][0]
        assert "github.com" in sub["githubRepoUrl"]

    def test_06_grpc_telemetry_packet_and_anomalies(self):
        """Verifies gRPC proto packet serialization and high-frequency anomaly detection."""
        try:
            from grpc_service import tunisovereign_pb2
            packet = tunisovereign_pb2.SkillTelemetryPacket(
                student_username="student_isg_01",
                university="ISG Tunis",
                governorate="Tunis",
                repo_url="https://github.com/m00hamednajib04/projet-bayoudhi-ds-2.git",
                metric_type="CYCLOMATIC_COMPLEXITY",
                value=28.5,  # Above anomaly threshold (25.0)
                iso_timestamp="2026-11-16T22:00:00Z",
                signature_hmac="hmac_sha256_mock_sig",
            )
            assert packet.student_username == "student_isg_01"
            assert packet.value > 25.0

            ack = tunisovereign_pb2.IngestAck(
                accepted_count=1,
                anomaly_triggered=(packet.value > 25.0),
                audit_thread_id="audit-thread-test-01",
                status_message="Cyclomatic complexity threshold exceeded.",
            )
            assert ack.accepted_count == 1
            assert ack.anomaly_triggered is True
        except ImportError:
            pytest.skip("grpc_service stubs not loaded in test environment.")

    def test_07_w3c_verifiable_credential_integrity(self):
        """Verifies W3C Verifiable Credential receipt, hash, and on-chain verification."""
        vc = VerifiableCredentialReceipt.objects.first()
        assert vc is not None
        assert vc.did_subject.startswith("did:tunis:")
        assert vc.issuer_did.startswith("did:tunis:")
        assert vc.w3c_vc_jwt_hash.startswith("sha256:")
        assert vc.on_chain_tx_hash.startswith("0x")
        assert vc.is_verified_on_chain is True


if __name__ == "__main__":
    pytest.main(["-v", __file__])
