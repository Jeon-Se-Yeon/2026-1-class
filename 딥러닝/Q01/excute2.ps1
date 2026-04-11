foreach ($var in 1..32) {
    $tmp = ".\Q01_{0:d2}.py" -f $var
    Write-Host "Running: $tmp"
    
    # 파일이 있는지 확인하고 실행
    if (Test-Path $tmp) {
        python $tmp
    } else {
        Write-Warning "File not found: $tmp"
    }
    Write-Host ""
}