# TuniSovereign-AI Interactive Launcher Script
# ISG Tunis - DS2 Capstone (2026-2027)

Write-Host "=================================================================" -ForegroundColor Red
Write-Host "🇹🇳 TuniSovereign-AI: Multi-Protocol Autonomous Cockpit Launcher" -ForegroundColor Yellow
Write-Host "=================================================================" -ForegroundColor Red
Write-Host "1. Launch Streamlit Geospatial Command Center (:8501)"
Write-Host "2. Launch Django 6 REST & Strawberry GraphQL Server (:8000)"
Write-Host "3. Launch Binary gRPC Telemetry Server (:50051)"
Write-Host "4. Run Complete End-to-End Pytest Verification (7 Tests)"
Write-Host "5. Run IsolationForest ML Anomaly Benchmark"
Write-Host "6. Run LangGraph Cyclic Agent Loop Demo"
Write-Host "Q. Exit"
Write-Host "-----------------------------------------------------------------"

$choice = Read-Host "Select an option [1-6, Q]"

switch ($choice) {
    "1" {
        Write-Host "Starting Streamlit Cockpit on http://localhost:8501 ..." -ForegroundColor Green
        streamlit run dashboard/streamlit_command_center.py
    }
    "2" {
        Write-Host "Starting Django Server on http://localhost:8000 ..." -ForegroundColor Green
        python backend/manage.py runserver 8000
    }
    "3" {
        Write-Host "Starting gRPC Ingestion Servicer on port 50051 ..." -ForegroundColor Green
        python grpc_service/server.py
    }
    "4" {
        Write-Host "Executing Pytest Test Suite across all 6 layers ..." -ForegroundColor Cyan
        python -m pytest tests/test_e2e_pipeline.py -v
    }
    "5" {
        Write-Host "Running IsolationForest ML Benchmark ..." -ForegroundColor Magenta
        python backend/tunisovereign_core/ml_anomaly.py
    }
    "6" {
        Write-Host "Running LangGraph Cyclic Agent Swarm Demo ..." -ForegroundColor Yellow
        python agent/langgraph_agent.py
    }
    "Q" {
        Write-Host "Exiting." -ForegroundColor Gray
    }
    Default {
        Write-Host "Invalid option selected." -ForegroundColor Red
    }
}

