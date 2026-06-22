Set-Location "C:\Users\mkwes\Desktop\FREDERICK ENGINEERING AND CONSTRUCTION"
$gh = Join-Path $env:ProgramFiles "GitHub CLI\gh.exe"

if (-not (Test-Path $gh)) {
    Write-Error "GitHub CLI not found at $gh"
    exit 1
}

& $gh auth status
if ($LASTEXITCODE -ne 0) {
    Write-Error "GitHub CLI is not authenticated. Run: gh auth login"
    exit 1
}

& $gh repo create "Frederick Engineering and Construction" --public --source . --remote origin --push
exit $LASTEXITCODE
