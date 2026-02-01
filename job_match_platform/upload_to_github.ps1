$ErrorActionPreference = "Stop"

Write-Host "Setting up Git repository for Job Matching Platform..." -ForegroundColor Cyan

# Check if git is installed
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Error "Git is not installed! Please install Git first."
    exit 1
}

# Ask for credentials if needed
$email = git config user.email
if (-not $email) {
    $email = Read-Host "Enter your email for Git"
    git config user.email "$email"
}

$name = git config user.name
if (-not $name) {
    $name = Read-Host "Enter your name for Git"
    git config user.name "$name"
}

# Re-add files
Write-Host "Adding files..."
git add .

# Commit
Write-Host "Committing..."
try {
    git commit -m "Initial commit of Job Matching Platform"
} catch {
    Write-Host "Nothing to commit or commit failed (might be already committed)." -ForegroundColor Yellow
}

# Remote
$repoUrl = Read-Host "Enter your GitHub Repository URL (e.g., https://github.com/user/repo.git)"
if ($repoUrl) {
    try {
        git remote remove origin 2>$null
    } catch {}
    
    git remote add origin $repoUrl
    git branch -M main
    
    Write-Host "Pushing to GitHub..." // turbo
    git push -u origin main
    
    Write-Host "Success! Code is on GitHub." -ForegroundColor Green
} else {
    Write-Warning "No URL provided. Skipping push."
}

Read-Host "Press Enter to exit..."
