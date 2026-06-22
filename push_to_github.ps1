Set-Location "C:\Users\mkwes\Desktop\FREDERICK ENGINEERING AND CONSTRUCTION"

# Add remote origin
git remote add origin https://github.com/101dalmartians-sudo/Frederick-Engineering-and-Construction.git

# Verify remote
Write-Host "Remote configured:"
git remote -v

# Push to main branch
Write-Host ""
Write-Host "Pushing commit to GitHub..."
git push -u origin main

Write-Host ""
Write-Host "Repository published successfully!"
git log --oneline -n 3
