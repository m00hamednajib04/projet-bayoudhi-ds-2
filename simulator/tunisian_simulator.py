"""
Tunisian University Skills Telemetry & Anomaly Stream Simulator
Generates signed student code submission telemetry across ISG Tunis, ESEN Manouba, ENSI, and IHEC,
and features a full binary gRPC streaming client sending packets to port 50051.
"""
import hashlib
import hmac
import random
import sys
import os
from datetime import datetime, timezone

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "grpc_service"))

import grpc
import tunisovereign_pb2
import tunisovereign_pb2_grpc

TUNISIAN_UNIVERSITY_STUDENTS = [
    {"username": "student_isg_01", "university": "ISG Tunis", "governorate": "Tunis", "repo": "https://github.com/m00hamednajib04/projet-bayoudhi-ds-2.git"},
    {"username": "student_esen_02", "university": "ESEN Manouba", "governorate": "Manouba", "repo": "https://github.com/esen-student/ds2-skills.git"},
    {"username": "student_ensi_03", "university": "ENSI Tunis", "governorate": "Ariana", "repo": "https://github.com/ensi-student/tuniskill-agent.git"},
    {"username": "student_ihec_04", "university": "IHEC Carthage", "governorate": "Tunis", "repo": "https://github.com/ihec-student/blockchain-audit.git"},
    {"username": "student_kasserine_05", "university": "ISET Kasserine", "governorate": "Kasserine", "repo": "https://github.com/iset-kas/candidate-skills.git"},
]


def generate_telemetry_packets(batches: int = 15, secret_key: str = "tuniskill-hmac-2026") -> list:
    """Generates signed SkillTelemetryPacket objects ready for gRPC binary transport."""
    rng = random.Random(42)
    packets = []

    for i in range(batches):
        stud = rng.choice(TUNISIAN_UNIVERSITY_STUDENTS)
        metric = rng.choice(["COMMIT_ACTIVITY", "CODE_COMPLEXITY", "TEST_COVERAGE", "SKILL_INVOCATION"])

        if metric == "CODE_COMPLEXITY":
            val = round(rng.uniform(0.65, 0.95), 3)
        elif metric == "TEST_COVERAGE":
            val = round(rng.uniform(75.0, 99.0), 2)
        else:
            val = float(rng.randint(5, 45))

        iso_ts = datetime.now(timezone.utc).isoformat()
        payload = f"{stud['username']}|{stud['university']}|{metric}|{val}|{iso_ts}"
        sig = hmac.new(secret_key.encode("utf-8"), payload.encode("utf-8"), hashlib.sha256).hexdigest()

        packet = tunisovereign_pb2.SkillTelemetryPacket(
            student_username=stud["username"],
            university=stud["university"],
            governorate=stud["governorate"],
            repo_url=stud["repo"],
            metric_type=metric,
            value=val,
            iso_timestamp=iso_ts,
            signature_hmac=sig,
        )
        packets.append(packet)

    return packets


def send_telemetry_stream_grpc(target_host: str = "localhost:50051", packet_count: int = 10):
    """
    Real gRPC Client:
    Opens a binary HTTP/2 gRPC channel, streams telemetry packets to TelemetryIngestService,
    and displays the server's IngestAck response.
    """
    print(f"\n[gRPC Client] Connecting to {target_host}...")
    try:
        with grpc.insecure_channel(target_host) as channel:
            stub = tunisovereign_pb2_grpc.TelemetryIngestServiceStub(channel)
            packets = generate_telemetry_packets(batches=packet_count)

            def packet_iterator():
                for p in packets:
                    yield p

            print(f"[gRPC Client] Streaming {len(packets)} binary packets to server...")
            ack = stub.StreamTelemetry(packet_iterator(), timeout=5)
            print("[gRPC Client] ✅ Server IngestAck Received:")
            print(f"  • Accepted Count:    {ack.accepted_count}")
            print(f"  • Anomaly Triggered: {ack.anomaly_triggered}")
            print(f"  • Audit Thread ID:   {ack.audit_thread_id}")
            print(f"  • Status Message:    {ack.status_message}")
            return ack
    except grpc.RpcError as exc:
        print(f"[gRPC Client] ⚠️ Server unreachable ({exc.code()}): Run 'python grpc_service/server.py' first.")
        return None


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--client":
        send_telemetry_stream_grpc()
    else:
        sample = generate_telemetry_packets(batches=5)
        print(f"Generated {len(sample)} signed gRPC SkillTelemetryPacket objects.")
        print("Sample packet:", sample[0])
        print("\nTip: Run 'python simulator/tunisian_simulator.py --client' to stream live via gRPC to server.")
