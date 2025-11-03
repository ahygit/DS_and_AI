# Quick UI Testing Script - Open all interfaces at once

Write-Host "🚀 LLMOps RAG Lab - Quick UI Test" -ForegroundColor Green
Write-Host "=================================" -ForegroundColor Green

# Check if server is running
try {
    $healthCheck = Invoke-RestMethod -Uri "http://localhost:8002/health" -Method GET -TimeoutSec 5
    if ($healthCheck.ok) {
        Write-Host "✅ Server is running and healthy!" -ForegroundColor Green
        
        Write-Host "`nOpening browser interfaces..." -ForegroundColor Yellow
        
        # Open interactive testing UI
        Write-Host "📱 Custom Interactive UI: http://localhost:8002/ui" -ForegroundColor Cyan
        Start-Process "http://localhost:8002/ui"
        
        Start-Sleep 2
        
        # Open FastAPI docs
        Write-Host "📚 FastAPI Documentation: http://localhost:8002/docs" -ForegroundColor Cyan
        Start-Process "http://localhost:8002/docs"
        
        Start-Sleep 2
        
        # Open alternative docs
        Write-Host "📖 Alternative Documentation: http://localhost:8002/redoc" -ForegroundColor Cyan
        Start-Process "http://localhost:8002/redoc"
        
        Write-Host "`n🎯 All interfaces opened! You can now:" -ForegroundColor Green
        Write-Host "   • Use the Custom UI for easy question testing" -ForegroundColor White
        Write-Host "   • Use FastAPI Docs for detailed API exploration" -ForegroundColor White
        Write-Host "   • Use ReDoc for comprehensive documentation" -ForegroundColor White
        
    } else {
        Write-Host "❌ Server health check failed" -ForegroundColor Red
    }
} catch {
    Write-Host "❌ Server is not running or not accessible on port 8002" -ForegroundColor Red
    Write-Host "`nTo start the server, run:" -ForegroundColor Yellow
    Write-Host "   cd llmops-lab" -ForegroundColor White
    Write-Host "   python run_server.py" -ForegroundColor White
    Write-Host "`nThen run this script again." -ForegroundColor Yellow
}