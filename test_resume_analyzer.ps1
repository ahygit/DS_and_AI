# Resume Analyzer Test Script
# This script tests the resume analyzer functionality

Write-Host "=== Resume Analyzer Test Suite ===" -ForegroundColor Green
Write-Host ""

# Function to test an endpoint safely
function Test-Endpoint {
    param(
        [string]$Url,
        [string]$Method = "GET",
        [hashtable]$Body = $null,
        [string]$ContentType = "application/json"
    )
    
    try {
        Write-Host "Testing: $Method $Url" -ForegroundColor Yellow
        
        if ($Body) {
            $jsonBody = $Body | ConvertTo-Json -Depth 10
            $response = Invoke-WebRequest -Uri $Url -Method $Method -Body $jsonBody -ContentType $ContentType -UseBasicParsing
        } else {
            $response = Invoke-WebRequest -Uri $Url -Method $Method -UseBasicParsing
        }
        
        Write-Host "✅ Success: Status $($response.StatusCode)" -ForegroundColor Green
        Write-Host "Response: $($response.Content)" -ForegroundColor White
        Write-Host ""
        return $true
    }
    catch {
        Write-Host "❌ Error: $($_.Exception.Message)" -ForegroundColor Red
        Write-Host ""
        return $false
    }
}

# Test 1: Health Check
Write-Host "=== Test 1: Health Check ===" -ForegroundColor Cyan
Test-Endpoint -Url "http://localhost:8002/health"

# Test 2: List Sources  
Write-Host "=== Test 2: List Sources ===" -ForegroundColor Cyan
Test-Endpoint -Url "http://localhost:8002/sources"

# Test 3: Chat with Sample Data
Write-Host "=== Test 3: Chat Functionality ===" -ForegroundColor Cyan
$chatBody = @{
    question = "What programming languages does John Doe know?"
}
Test-Endpoint -Url "http://localhost:8002/chat" -Method "POST" -Body $chatBody

# Test 4: Chat with Source Filter
Write-Host "=== Test 4: Chat with Source Filter ===" -ForegroundColor Cyan  
$chatBodyFiltered = @{
    question = "Tell me about Sarah's marketing experience"
    source_id = "sarah_smith_marketing"
}
Test-Endpoint -Url "http://localhost:8002/chat" -Method "POST" -Body $chatBodyFiltered

Write-Host "=== Test Suite Complete ===" -ForegroundColor Green
Write-Host ""
Write-Host "Note: If any tests failed, the server may have shut down." -ForegroundColor Yellow
Write-Host "Access the application through the browser at:" -ForegroundColor Cyan
Write-Host "- UI: http://localhost:8002/ui" -ForegroundColor White
Write-Host "- API Docs: http://localhost:8002/docs" -ForegroundColor White