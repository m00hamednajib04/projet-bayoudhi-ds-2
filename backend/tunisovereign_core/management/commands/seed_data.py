from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
import random
import uuid

from tunisovereign_core.models import (
    StakeholderUser,
    CooperativeUnit,
    ResourceNodePlot,
    TelemetryReading,
    AnomalyAndForecastEvent,
    AgentLoopExecution,
    OnChainZKReceipt,
)


class Command(BaseCommand):
    help = "Seeds database with realistic Tunisian GDA cooperatives, nodes, users and telemetry data."

    def handle(self, *args, **options):
        self.stdout.write("Seeding TuniSovereign database...")

        # 1. Create Users for all 4 RBAC Roles
        admin_user, _ = StakeholderUser.objects.get_or_create(
            username="admin_tunis",
            defaults={
                "email": "admin@sovereign.tn",
                "role": StakeholderUser.Role.NATIONAL_ADMIN,
                "governorate": "Tunis",
                "wallet_address": "0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266",
                "preferred_dialect": "ar-TN",
                "is_staff": True,
                "is_superuser": True,
            },
        )
        admin_user.set_password("AdminPass2026!")
        admin_user.save()

        auditor_user, _ = StakeholderUser.objects.get_or_create(
            username="auditor_kasserine",
            defaults={
                "email": "auditor.kas@gda.tn",
                "role": StakeholderUser.Role.REGIONAL_AUDITOR,
                "governorate": "Kasserine",
                "wallet_address": "0x70997970C51812dc3A010C7d01b50e0d17dc79C8",
                "preferred_dialect": "ar-TN",
            },
        )
        auditor_user.set_password("AuditorPass2026!")
        auditor_user.save()

        farmer_user, _ = StakeholderUser.objects.get_or_create(
            username="farmer_sbeitla",
            defaults={
                "email": "farmer.sbeitla@coop.tn",
                "role": StakeholderUser.Role.COOP_MEMBER,
                "governorate": "Kasserine",
                "wallet_address": "0x3C44CdDdB6a900fa2b585dd299e03d12FA4293BC",
                "preferred_dialect": "ar-TN",
            },
        )
        farmer_user.set_password("FarmerPass2026!")
        farmer_user.save()

        agent_user, _ = StakeholderUser.objects.get_or_create(
            username="agent_langgraph_mcp",
            defaults={
                "email": "agent@sovereign-ai.tn",
                "role": StakeholderUser.Role.AGENT_SERVICE,
                "governorate": "National",
                "wallet_address": "0x90F79bf6EB2c4f870365E785982E1f101E93b906",
                "preferred_dialect": "ar-TN",
            },
        )
        agent_user.set_password("AgentService2026!")
        agent_user.save()

        # 2. Create Cooperatives across Interior Governorates
        coops_data = [
            ("GDA Sbeitla & Sabiba Sovereign Water Co-op", "Kasserine", 4200.0, "0x5FbDB2315678afecb367f032d93F642f64180aa3"),
            ("GDA Regueb Sidi Bouzid Agricultural Co-op", "Sidi_Bouzid", 4500.0, "0xe7f1725E7734CE288F8367e1Bb143E90bb3F0512"),
            ("GDA Metlaoui & Gafsa Aquifer Association", "Gafsa", 3800.0, "0x9fE46736679d2D9a65F0992F2272dE9f3c7fa6e0"),
            ("GDA Cherarda Kairouan Water Syndicate", "Kairouan", 4400.0, "0xCf7Ed3AccA5a467e9e704C703E8D87F634fB0Fc9"),
            ("GDA Nefta & Tozeur Date Palms Water Co-op", "Tozeur", 4000.0, "0xDc64a140Aa3E981100a9becA4E685f962f0cF6C9"),
        ]

        created_coops = []
        for name, gov, quota, contract_addr in coops_data:
            c, _ = CooperativeUnit.objects.get_or_create(
                name=name,
                defaults={
                    "governorate": gov,
                    "track_domain": "Track_01_TunicChain_Water_Agri",
                    "daily_quota_limit": quota,
                    "contract_address": contract_addr,
                },
            )
            created_coops.append(c)

        # 3. Create Resource Nodes
        nodes_meta = [
            ("KAS-SBEITLA-PLOT-04", created_coops[0], "Olive Orchards (Chemlali)"),
            ("KAS-SABIBA-PLOT-02", created_coops[0], "Apple Orchards"),
            ("SBZ-REGUEB-PLOT-02", created_coops[1], "Greenhouse Vegetables"),
            ("GAF-METLAOUI-NODE-01", created_coops[2], "Deep Aquifer Pump #3"),
            ("KAI-CHERARDA-PLOT-07", created_coops[3], "Cereal & Wheat Pivot"),
            ("TOZ-NEFTA-OASIS-03", created_coops[4], "Deglet Nour Date Palm Oasis"),
        ]

        created_nodes = []
        for code, coop, crop in nodes_meta:
            n, _ = ResourceNodePlot.objects.get_or_create(
                node_code=code,
                defaults={
                    "coop": coop,
                    "owner": farmer_user,
                    "crop_or_sector_type": crop,
                    "allocated_share_pct": 16.6,
                    "is_valve_or_dispatch_active": True,
                },
            )
            created_nodes.append(n)

        # 4. Generate Telemetry Readings
        now = timezone.now()
        rng = random.Random(42)
        for node in created_nodes:
            if not node.readings.exists():
                for h in range(48):
                    t = now - timedelta(hours=48 - h)
                    # Diurnal wave
                    moisture_val = 55.0 + 7.0 * (h % 24 - 12) / 12.0 + rng.uniform(-2, 2)
                    temp_val = 28.0 + 8.0 * (12 - abs(h % 24 - 12)) / 12.0 + rng.uniform(-1, 1)
                    TelemetryReading.objects.create(
                        node=node,
                        timestamp=t,
                        metric_type=TelemetryReading.MetricType.SOIL_MOISTURE,
                        value=round(moisture_val, 2),
                        ingestion_protocol="gRPC",
                    )
                    TelemetryReading.objects.create(
                        node=node,
                        timestamp=t,
                        metric_type=TelemetryReading.MetricType.TEMPERATURE,
                        value=round(temp_val, 2),
                        ingestion_protocol="gRPC",
                    )

        # 5. Seed sample Agent Loop Execution & On-Chain ZK Receipt
        if not AgentLoopExecution.objects.filter(thread_id="ds2-kasserine-seed-001").exists():
            exec_obj = AgentLoopExecution.objects.create(
                thread_id="ds2-kasserine-seed-001",
                trigger_source="Darja_Voice_Webhook",
                darja_transcript="Ya khouya fi Kasserine el sonda habtet 28% wel skhana 37 darja, lazmenna maa urgent!",
                parsed_intent_json={
                    "governorate": "Kasserine",
                    "intent": "URGENT_QUOTA_AND_ANOMALY_CHECK",
                    "requested_units": 3200.0,
                },
                mcp_tools_invoked=["FastMCP::calculate_sovereign_quota_allocation"],
                skills_executed=["DarjaDialectParserSkill", "TelemetryAnomalySkill", "ZKContractSettlementSkill"],
                final_recommendation="Approved 3,200L emergency release for Plot KAS-SBEITLA-PLOT-04. Anchored on-chain via ZK commitment.",
                confidence_score=0.942,
            )
            OnChainZKReceipt.objects.create(
                agent_execution=exec_obj,
                zk_commitment_hash="0x7b98ec43b497351b89efc11a002233445566778899aabbccddeeff0011223344",
                public_inputs_json={
                    "governorate": "Kasserine",
                    "approved_units": 3200.0,
                    "max_quota": 4200.0,
                    "quota_compliance_verified": True,
                },
                tx_hash="0x3f8a901c2d4e6f8a1234567890abcdef1234567890abcdef1234567890abcdef",
                block_number=1024,
                network_name="Foundry-Anvil-Local (ChainID 31337)",
                is_verified_on_chain=True,
            )

        self.stdout.write(self.style.SUCCESS("Successfully seeded TuniSovereign database!"))

