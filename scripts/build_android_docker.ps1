param(
    [string[]]$BuildArgs = @("android", "debug"),
    [string]$ImageTag = "jarvis-buildozer:latest"
)

Write-Host "Building Docker image $ImageTag..."
docker build -f docker/Dockerfile.buildozer -t $ImageTag .
if ($LASTEXITCODE -ne 0) {
    throw "Docker build failed"
}

Write-Host "Running buildozer $($BuildArgs -join ' ') inside container..."
docker run --rm -it `
    -v "${PWD}:/workspace" `
    -w /workspace `
    $ImageTag `
    buildozer $BuildArgs



