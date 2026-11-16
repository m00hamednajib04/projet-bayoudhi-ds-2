from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
import random

from tunisovereign_core.models import (
    StakeholderUser,
    Cohort,
    SkillStandard,
    ProjectSubmission,
    AuditFinding,
    VerifiableCredentialReceipt,
    SkillTelemetryReading,
)


class Command(BaseCommand):
    help = "Seeds database with realistic Track 06 TuniSkill-DID cohorts, students, standards, audits, and W3C credentials."

    def handle(self, *args, **options):
        self.stdout.write(self.style.MIGRATE_HEADING("Seeding TuniSkill-DID Track 06 database..."))

        # 1. Create Users for all 4 Track 06 RBAC Roles
        admin_user, _ = StakeholderUser.objects.get_or_create(
            username="admin_tunis",
            defaults={
                "email": "admin@tuniskill.tn",
                "role": StakeholderUser.Role.MENTOR_AUDITOR,
                "university_or_company": "ISG Tunis / Ministère Enseignement Supérieur",
                "governorate": "Tunis",
                "did_identifier": "did:tunis:admin:isg:01",
                "wallet_address": "0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266",
                "preferred_dialect": "ar-TN",
                "is_staff": True,
                "is_superuser": True,
            },
        )
        admin_user.set_password("AdminPass2026!")
        admin_user.save()

        auditor_user, _ = StakeholderUser.objects.get_or_create(
            username="prof_bayoudhi_auditor",
            defaults={
                "email": "homework.isg@gmail.com",
                "role": StakeholderUser.Role.MENTOR_AUDITOR,
                "university_or_company": "ISG Tunis (Institut Supérieur de Gestion de Tunis)",
                "governorate": "Tunis",
                "did_identifier": "did:tunis:auditor:isg:chaouki",
                "wallet_address": "0x70997970C51812dc3A010C7d01b50e0d17dc79C8",
                "preferred_dialect": "ar-TN",
            },
        )
        auditor_user.set_password("AuditorPass2026!")
        auditor_user.save()

        student_user, _ = StakeholderUser.objects.get_or_create(
            username="student_isg_01",
            defaults={
                "email": "student.isg@tuniskill.tn",
                "role": StakeholderUser.Role.STUDENT,
                "university_or_company": "ISG Tunis - 3ème BIS DS2",
                "governorate": "Tunis",
                "did_identifier": "did:tunis:student:isg:2026:001",
                "wallet_address": "0x3C44CdDdB6a900fa2b585dd299e03d12FA4293BC",
                "preferred_dialect": "ar-TN",
            },
        )
        student_user.set_password("StudentPass2026!")
        student_user.save()

        student_user_2, _ = StakeholderUser.objects.get_or_create(
            username="student_insat_02",
            defaults={
                "email": "student.insat@tuniskill.tn",
                "role": StakeholderUser.Role.STUDENT,
                "university_or_company": "INSAT - GL4 Software Engineering",
                "governorate": "Ariana",
                "did_identifier": "did:tunis:student:insat:2026:042",
                "wallet_address": "0x15d34AAf54267DB7D7c367839AAf71A00a2C6A65",
                "preferred_dialect": "ar-TN",
            },
        )
        student_user_2.set_password("StudentPass2026!")
        student_user_2.save()

        recruiter_user, _ = StakeholderUser.objects.get_or_create(
            username="recruiter_vermeg",
            defaults={
                "email": "recruiter@vermeg.com",
                "role": StakeholderUser.Role.ENTERPRISE_RECRUITER,
                "university_or_company": "Vermeg Tunisia (Financial Software)",
                "governorate": "Tunis",
                "did_identifier": "did:tunis:recruiter:vermeg:01",
                "wallet_address": "0x90F79bf6EB2c4f870365E785982E1f101E93b906",
                "preferred_dialect": "ar-TN",
            },
        )
        recruiter_user.set_password("RecruiterPass2026!")
        recruiter_user.save()

        recruiter_user_2, _ = StakeholderUser.objects.get_or_create(
            username="recruiter_sofrecom",
            defaults={
                "email": "careers@sofrecom.tn",
                "role": StakeholderUser.Role.ENTERPRISE_RECRUITER,
                "university_or_company": "Sofrecom Tunisie (Orange Group)",
                "governorate": "Tunis",
                "did_identifier": "did:tunis:recruiter:sofrecom:02",
                "wallet_address": "0x9965507D1a55bcC2695C58ba16FB37d819B0A4dc",
                "preferred_dialect": "ar-TN",
            },
        )
        recruiter_user_2.set_password("RecruiterPass2026!")
        recruiter_user_2.save()

        agent_user, _ = StakeholderUser.objects.get_or_create(
            username="agent_tuniskill_autonomous",
            defaults={
                "email": "agent@tuniskill.ai",
                "role": StakeholderUser.Role.AGENT_SERVICE,
                "university_or_company": "TuniSkill Autonomous Multi-Agent Swarm",
                "governorate": "National",
                "did_identifier": "did:tunis:agent:auditor:v1",
                "wallet_address": "0x976EA74026E72CD55542b50F74776C7a40b95146",
                "preferred_dialect": "ar-TN",
            },
        )
        agent_user.set_password("AgentPass2026!")
        agent_user.save()

        self.stdout.write(self.style.SUCCESS(f"Created 7 users representing all 4 roles."))

        # 2. Create Skill Standards (National Industry Competencies)
        standards_data = [
            ("SKILL-DJANGO6-ARCH", "Django 6 Multi-Protocol Enterprise Backend", SkillStandard.Category.SOFTWARE_ARCHITECTURE, 1.00),
            ("SKILL-GRAPHQL-DATALOADER", "Strawberry GraphQL Schema with Batch DataLoaders", SkillStandard.Category.SOFTWARE_ARCHITECTURE, 0.95),
            ("SKILL-GRPC-STREAM", "Bidirectional proto3 gRPC Microservices", SkillStandard.Category.SOFTWARE_ARCHITECTURE, 0.90),
            ("SKILL-W3C-DID", "W3C Verifiable Credentials & Decentralized Identifiers", SkillStandard.Category.BLOCKCHAIN_ZK, 0.95),
            ("SKILL-AI-SWARM", "Autonomous LangGraph Swarm & Reasoning Loops", SkillStandard.Category.AI_ENGINEERING, 0.90),
            ("SKILL-POSTGRES-REDIS", "High-Concurrency PostgreSQL & Redis Ingress", SkillStandard.Category.DATA_INTELLIGENCE, 0.85),
            ("SKILL-DOCKER-ORCH", "Production Docker Compose Multi-Service Architecture", SkillStandard.Category.SOFTWARE_ARCHITECTURE, 0.85),
        ]

        created_standards = []
        for code, name, category, weight in standards_data:
            std, _ = SkillStandard.objects.get_or_create(
                code=code,
                defaults={
                    "name": name,
                    "category": category,
                    "industry_demand_weight": weight,
                    "is_active": True,
                },
            )
            created_standards.append(std)

        self.stdout.write(self.style.SUCCESS(f"Created {len(created_standards)} national skill standards."))

        # 3. Create Academic Cohorts
        cohorts_data = [
            ("3-BI & 3-BIS DS2 Capstone 2026-2027", "ISG Tunis (Institut Supérieur de Gestion)", "Tunis", "2026-2027", 7),
            ("GL4 Distributed Systems Cohort 2026", "INSAT (Institut National des Sciences Appliquées)", "Ariana", "2026-2027", 6),
            ("ESPRIT SIM Cloud & Web3 Capstone 2026", "ESPRIT (École Supérieure Privée d'Ingénierie)", "Ariana", "2026-2027", 6),
            ("ENSI Software Engineering Final Year", "ENSI (École Nationale des Sciences de l'Informatique)", "Manouba", "2026-2027", 5),
            ("FSEGS Sfax Data Science & AI Master", "FSEGS Sfax (Faculté des Sciences Éco et de Gestion)", "Sfax", "2026-2027", 5),
            ("ISG Sousse Business Intelligence 2026", "ISG Sousse", "Sousse", "2026-2027", 4),
            ("FSEG Mahdia FinTech & Audit Cohort", "FSEG Mahdia", "Mahdia", "2026-2027", 4),
            ("FS Gafsa Computer Engineering 2026", "FS Gafsa", "Gafsa", "2026-2027", 4),
        ]

        created_cohorts = []
        for name, inst, gov, year, skills_count in cohorts_data:
            cohort, _ = Cohort.objects.get_or_create(
                name=name,
                defaults={
                    "institution": inst,
                    "governorate": gov,
                    "academic_year": year,
                    "target_skills_count": skills_count,
                },
            )
            created_cohorts.append(cohort)

        self.stdout.write(self.style.SUCCESS(f"Created {len(created_cohorts)} university cohorts."))

        # 4. Create Project Submissions
        sub1, _ = ProjectSubmission.objects.get_or_create(
            student=student_user,
            project_title="TuniSkill-DID: Autonomous Skills-Mismatch Auditor & W3C Credential Marketplace",
            defaults={
                "cohort": created_cohorts[0],  # ISG Tunis
                "github_repo_url": "https://github.com/m00hamednajib04/projet-bayoudhi-ds-2.git",
                "commit_hash": "a8f3b9c7e1d4c2a5b6f0e9d8c7b6a5f4e3d2c1b0",
                "status": ProjectSubmission.Status.SKILLS_VERIFIED,
                "code_lines_count": 4850,
                "complexity_score": 18.5,
            },
        )

        sub2, _ = ProjectSubmission.objects.get_or_create(
            student=student_user_2,
            project_title="Web3 Decentralized Credential Protocol for Tunisian Engineering Graduates",
            defaults={
                "cohort": created_cohorts[1],  # INSAT
                "github_repo_url": "https://github.com/insat-lab/web3-vc-issuer.git",
                "commit_hash": "e1d4c2a5b6f0e9d8c7b6a5f4e3d2c1b0a8f3b9c7",
                "status": ProjectSubmission.Status.IN_AUDIT,
                "code_lines_count": 3200,
                "complexity_score": 14.2,
            },
        )

        self.stdout.write(self.style.SUCCESS("Created student project submissions."))

        # 5. Create Audit Finding by Auditor / Agent
        finding1, _ = AuditFinding.objects.get_or_create(
            submission=sub1,
            defaults={
                "auditor_agent": agent_user,
                "detected_skills_json": [
                    "SKILL-DJANGO6-ARCH",
                    "SKILL-GRAPHQL-DATALOADER",
                    "SKILL-GRPC-STREAM",
                    "SKILL-W3C-DID",
                    "SKILL-AI-SWARM",
                    "SKILL-POSTGRES-REDIS",
                ],
                "missing_critical_skills_json": [],
                "skills_match_score": 96.5,
                "plagiarism_risk_score": 0.02,
                "audit_verdict": AuditFinding.Verdict.COMPLIANT,
            },
        )

        finding2, _ = AuditFinding.objects.get_or_create(
            submission=sub2,
            defaults={
                "auditor_agent": auditor_user,
                "detected_skills_json": [
                    "SKILL-W3C-DID",
                    "SKILL-POSTGRES-REDIS",
                    "SKILL-DOCKER-ORCH",
                ],
                "missing_critical_skills_json": [
                    "SKILL-GRAPHQL-DATALOADER",
                    "SKILL-GRPC-STREAM",
                ],
                "skills_match_score": 72.0,
                "plagiarism_risk_score": 0.04,
                "audit_verdict": AuditFinding.Verdict.MISMATCH_DETECTED,
            },
        )

        self.stdout.write(self.style.SUCCESS("Created audit findings with skill match scores."))

        # 6. Issue W3C Verifiable Credential Receipt
        vc_receipt, _ = VerifiableCredentialReceipt.objects.get_or_create(
            submission=sub1,
            defaults={
                "student": student_user,
                "did_subject": student_user.did_identifier,
                "issuer_did": auditor_user.did_identifier,
                "w3c_vc_jwt_hash": "sha256:7f83b1657ff1fc53b92dc18148a1d65dfc2d4b1fa3d677284addd200126d9069",
                "on_chain_tx_hash": "0x9a8b7c6d5e4f3a2b1c0d9e8f7a6b5c4d3e2f1a0b9c8d7e6f5a4b3c2d1e0f9a8b",
                "block_number": 1892045,
                "is_verified_on_chain": True,
            },
        )

        self.stdout.write(self.style.SUCCESS(f"Created on-chain W3C Credential receipt (TX: {vc_receipt.on_chain_tx_hash[:18]}...)."))

        # 7. Seed Ingestion Telemetry Readings
        now = timezone.now()
        readings = [
            (sub1, SkillTelemetryReading.MetricType.CODE_COMPLEXITY, 18.5, "gRPC"),
            (sub1, SkillTelemetryReading.MetricType.TEST_COVERAGE, 94.0, "gRPC"),
            (sub1, SkillTelemetryReading.MetricType.COMMIT_ACTIVITY, 12.0, "REST"),
            (sub1, SkillTelemetryReading.MetricType.SKILL_INVOCATION, 45.0, "GraphQL"),
            (sub2, SkillTelemetryReading.MetricType.CODE_COMPLEXITY, 14.2, "REST"),
            (sub2, SkillTelemetryReading.MetricType.TEST_COVERAGE, 68.0, "REST"),
            (sub2, SkillTelemetryReading.MetricType.COMMIT_ACTIVITY, 5.0, "REST"),
        ]

        for sub, metric, val, proto in readings:
            SkillTelemetryReading.objects.create(
                submission=sub,
                metric_type=metric,
                value=val,
                ingestion_protocol=proto,
                timestamp=now - timedelta(minutes=random.randint(5, 120)),
            )

        self.stdout.write(self.style.SUCCESS(f"Created {len(readings)} skill telemetry readings."))
        self.stdout.write(self.style.SUCCESS("Seeding completed successfully for Track 06 TuniSkill-DID!"))
