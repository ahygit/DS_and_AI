# Step 10: Test Your RAG System (PowerShell Equivalent)
# This script replicates the bash curl commands using PowerShell

Write-Host "=== Step 10: Testing RAG System (PowerShell) ===" -ForegroundColor Green
Write-Host "Original bash commands converted to PowerShell`n" -ForegroundColor Yellow

# Start server in background (same as our test_api.py but simplified)
Write-Host "🚀 Starting FastAPI server..." -ForegroundColor Blue
Start-Process -FilePath "C:/Users/abadi/project/llmops/.venv/Scripts/python.exe" -ArgumentList "run_server.py" -WindowStyle Hidden
Start-Sleep 3

try {
    # Test 1: Health check (equivalent to: curl -s http://localhost:9000/health | jq .)
    Write-Host "1. Health Check Test:" -ForegroundColor Cyan
    Write-Host "   PowerShell equivalent of: curl -s http://localhost:9000/health | jq ." -ForegroundColor DarkGray
    
    $healthResponse = Invoke-RestMethod -Uri "http://localhost:8001/health" -Method GET
    Write-Host "   Expected: {`"ok`": true}" -ForegroundColor DarkGray
    Write-Host "   Actual:   " -NoNewline -ForegroundColor White
    $healthResponse | ConvertTo-Json -Compress
    
    if ($healthResponse.ok -eq $true) {
        Write-Host "   ✅ Health check PASSED" -ForegroundColor Green
    } else {
        Write-Host "   ❌ Health check FAILED" -ForegroundColor Red
    }

    Write-Host ""

    # Test 2: RAG endpoint (equivalent to: curl -s http://localhost:9000/chat -H "Content-Type: application/json" -d '{"question":"What does this project do?"}' | jq .)
    Write-Host "2. RAG Chat Endpoint Test:" -ForegroundColor Cyan
    Write-Host "   PowerShell equivalent of: curl -s http://localhost:9000/chat -H `"Content-Type: application/json`" -d '{`"question`":`"What does this project do?`"}' | jq ." -ForegroundColor DarkGray
    
    $chatRequest = @{
        question = "What does this project do?"
    } | ConvertTo-Json
    
    $chatResponse = Invoke-RestMethod -Uri "http://localhost:8001/chat" -Method POST -ContentType "application/json" -Body $chatRequest
    
    Write-Host "   Question: What does this project do?" -ForegroundColor White
    Write-Host "   Answer: " -NoNewline -ForegroundColor White
    Write-Host $chatResponse.answer -ForegroundColor Yellow
    Write-Host "   Citations: $($chatResponse.citations.Count) found" -ForegroundColor White
    
    if ($chatResponse.citations) {
        foreach ($citation in $chatResponse.citations) {
            Write-Host "     - $($citation.doc_id) (score: $([math]::Round($citation.score, 3)))" -ForegroundColor DarkYellow
        }
    }
    
    Write-Host "   ✅ RAG endpoint PASSED" -ForegroundColor Green

} catch {
    Write-Host "   ❌ Test FAILED: $($_.Exception.Message)" -ForegroundColor Red
} finally {
    Write-Host "`n🌐 Server endpoints:" -ForegroundColor Blue
    Write-Host "   Health: http://localhost:8001/health" -ForegroundColor White
    Write-Host "   Chat:   http://localhost:8001/chat" -ForegroundColor White
    Write-Host "   Docs:   http://localhost:8001/docs" -ForegroundColor White
}

Write-Host "`n✅ Step 10 Testing Complete!" -ForegroundColor Green