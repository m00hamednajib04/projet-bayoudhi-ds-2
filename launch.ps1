# TuniSkill-DID Interactive Launcher Script (Track 06)
# ISG Tunis - DS2 Capstone (2026-2027)

$PyCmd = if (Get-Command py -ErrorAction SilentlyContinue) { "py -3.11" } else { "python" }

Write-Host "=================================================================" -ForegroundColor Red
Write-Host "TuniSkill-DID (Track 06): Multi-Protocol Skills Auditor Cockpit" -ForegroundColor Yellow
Write-Host "Using Python runner: $PyCmd" -ForegroundColor Gray
Write-Host "=================================================================" -ForegroundColor Red
Write-Host "1. Launch Streamlit Geospatial Command Center (:8501)"
Write-Host "2. Launch Django 6 REST & Strawberry GraphQL Server (:8000)"
Write-Host "3. Launch Binary gRPC Telemetry Server (:50051)"
Write-Host "4. Run Complete End-to-End Pytest Verification Suite"
Write-Host "5. Run IsolationForest Code Telemetry ML Anomaly Benchmark"
Write-Host "6. Run LangGraph Cyclic Skills-Auditor Agent Demo"
Write-Host "7. Package Track 06 Submission Zip"
Write-Host "Q. Exit"
Write-Host "-----------------------------------------------------------------"

$choice = Read-Host "Select an option [1-7, Q]"

switch ($choice) {
    "1" {
        Write-Host "Starting Streamlit Cockpit on http://localhost:8501 ..." -ForegroundColor Green
        Invoke-Expression "$PyCmd -m streamlit run dashboard/streamlit_command_center.py"
    }
    "2" {
        Write-Host "Starting Django Server on http://localhost:8000 ..." -ForegroundColor Green
        Invoke-Expression "$PyCmd backend/manage.py runserver 8000"
    }
    "3" {
        Write-Host "Starting gRPC Ingestion Servicer on port 50051 ..." -ForegroundColor Green
        Invoke-Expression "$PyCmd grpc_service/server.py"
    }
    "4" {
        Write-Host "Executing Pytest Test Suite across all 6 layers ..." -ForegroundColor Cyan
        Invoke-Expression "$PyCmd -m pytest tests/test_e2e_pipeline.py -v"
    }
    "5" {
        Write-Host "Running IsolationForest ML Benchmark ..." -ForegroundColor Magenta
        Invoke-Expression "$PyCmd backend/tunisovereign_core/ml_anomaly.py"
    }
    "6" {
        Write-Host "Running LangGraph Cyclic Skills-Auditor Demo ..." -ForegroundColor Yellow
        Invoke-Expression "$PyCmd agent/langgraph_agent.py"
    }
    "7" {
        Write-Host "Packaging TuniSkill_DID_Track06_Submission_ISG_2026.zip ..." -ForegroundColor Green
        Invoke-Expression "$PyCmd package_submission.py"
    }
    "Q" {
        Write-Host "Exiting." -ForegroundColor Gray
    }
    Default {
        Write-Host "Invalid option selected." -ForegroundColor Red
    }
}
