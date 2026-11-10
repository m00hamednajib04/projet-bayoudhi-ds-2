import strawberry
from typing import List, Optional
from strawberry.types import Info
from strawberry.dataloader import DataLoader
from asgiref.sync import sync_to_async

from tunisovereign_core.models import (
    CooperativeUnit,
    ResourceNodePlot,
    TelemetryReading,
    AgentLoopExecution,
    OnChainZKReceipt,
)


@strawberry.type
class ZKReceiptType:
    zk_commitment_hash: str
    tx_hash: str
    block_number: int
    network_name: str
    is_verified_on_chain: bool


@strawberry.type
class AgentExecutionType:
    thread_id: str
    trigger_source: str
    darja_transcript: str
    final_recommendation: str
    confidence_score: float
    created_at: str
    zk_receipt: Optional[ZKReceiptType] = None


@strawberry.type
class ResourceNodeType:
    node_code: str
    crop_or_sector_type: str
    allocated_share_pct: float
    is_valve_or_dispatch_active: bool


@strawberry.type
class GovernorateCoopGraphType:
    id: str
    name: str
    governorate: str
    track_domain: str
    daily_quota_limit: float
    contract_address: str

    @strawberry.field
    async def nodes(self, info: Info) -> List[ResourceNodeType]:
        # Using DataLoader to batch fetch plots per cooperative (Zero N+1)
        loader = info.context.get("node_loader")
        if loader:
            return await loader.load(self.id)
        # Fallback sync-to-async
        @sync_to_async
        def get_nodes():
            coop = CooperativeUnit.objects.get(id=self.id)
            return [
                ResourceNodeType(
                    node_code=n.node_code,
                    crop_or_sector_type=n.crop_or_sector_type,
                    allocated_share_pct=n.allocated_share_pct,
                    is_valve_or_dispatch_active=n.is_valve_or_dispatch_active,
                )
                for n in coop.nodes.all()
            ]
        return await get_nodes()

    @strawberry.field
    async def recent_agent_executions(self, info: Info) -> List[AgentExecutionType]:
        # Using DataLoader to batch fetch agent executions (Zero N+1)
        loader = info.context.get("execution_loader")
        if loader:
            return await loader.load(self.governorate)
        @sync_to_async
        def get_execs():
            execs = AgentLoopExecution.objects.select_related("zk_receipt").order_by("-created_at")[:5]
            results = []
            for e in execs:
                zk = None
                if hasattr(e, "zk_receipt") and e.zk_receipt:
                    zk = ZKReceiptType(
                        zk_commitment_hash=e.zk_receipt.zk_commitment_hash,
                        tx_hash=e.zk_receipt.tx_hash,
                        block_number=e.zk_receipt.block_number,
                        network_name=e.zk_receipt.network_name,
                        is_verified_on_chain=e.zk_receipt.is_verified_on_chain,
                    )
                results.append(
                    AgentExecutionType(
                        thread_id=e.thread_id,
                        trigger_source=e.trigger_source,
                        darja_transcript=e.darja_transcript,
                        final_recommendation=e.final_recommendation,
                        confidence_score=e.confidence_score,
                        created_at=e.created_at.isoformat(),
                        zk_receipt=zk,
                    )
                )
            return results
        return await get_execs()


# ============================================================================
# DataLoader Batch Functions (Zero N+1 SQL Queries)
# ============================================================================
async def batch_load_nodes(coop_ids: List[str]) -> List[List[ResourceNodeType]]:
    @sync_to_async
    def query():
        plots = ResourceNodePlot.objects.filter(coop_id__in=coop_ids)
        mapping = {cid: [] for cid in coop_ids}
        for p in plots:
            mapping[str(p.coop_id)].append(
                ResourceNodeType(
                    node_code=p.node_code,
                    crop_or_sector_type=p.crop_or_sector_type,
                    allocated_share_pct=p.allocated_share_pct,
                    is_valve_or_dispatch_active=p.is_valve_or_dispatch_active,
                )
            )
        return [mapping.get(str(cid), []) for cid in coop_ids]
    return await query()


async def batch_load_executions(governorates: List[str]) -> List[List[AgentExecutionType]]:
    @sync_to_async
    def query():
        execs = list(AgentLoopExecution.objects.select_related("zk_receipt").order_by("-created_at")[:10])
        res_list = []
        for e in execs:
            zk = None
            if hasattr(e, "zk_receipt") and e.zk_receipt:
                zk = ZKReceiptType(
                    zk_commitment_hash=e.zk_receipt.zk_commitment_hash,
                    tx_hash=e.zk_receipt.tx_hash,
                    block_number=e.zk_receipt.block_number,
                    network_name=e.zk_receipt.network_name,
                    is_verified_on_chain=e.zk_receipt.is_verified_on_chain,
                )
            res_list.append(
                AgentExecutionType(
                    thread_id=e.thread_id,
                    trigger_source=e.trigger_source,
                    darja_transcript=e.darja_transcript,
                    final_recommendation=e.final_recommendation,
                    confidence_score=e.confidence_score,
                    created_at=e.created_at.isoformat(),
                    zk_receipt=zk,
                )
            )
        return [res_list for _ in governorates]
    return await query()


@strawberry.type
class Query:
    @strawberry.field
    def governorate_cooperatives(
        self, governorate: Optional[str] = None
    ) -> List[GovernorateCoopGraphType]:
        qs = CooperativeUnit.objects.all()
        if governorate:
            qs = qs.filter(governorate__iexact=governorate)
        return [
            GovernorateCoopGraphType(
                id=str(c.id),
                name=c.name,
                governorate=c.governorate,
                track_domain=c.track_domain,
                daily_quota_limit=c.daily_quota_limit,
                contract_address=c.contract_address or "0x0000000000000000000000000000000000000000",
            )
            for c in qs
        ]


schema = strawberry.Schema(query=Query)
