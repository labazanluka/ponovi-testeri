# Ponovi testeri: postavljanje u jednom koraku (pokreni u PowerShellu iz D:\ponovi-testeri)
#   powershell -ExecutionPolicy Bypass -File .\pokreni-postavljanje.ps1
# 1. setup.ps1: kljuc za sifriranje izvjestaja + Claude PRETPLATA (odaberi 1)
# 2. token koji smije samo citati privatni repozitorij labazanluka/ponovi
Write-Host ""
Write-Host "KORAK 1 od 2: Claude pretplata" -ForegroundColor Cyan
Write-Host "Kad pita 'Choose 1 or 2', upisi 1."
Write-Host "Kod dobijes ovako: otvori DRUGI PowerShell, upisi  claude setup-token  i kopiraj kod koji pocinje sa sk-ant-oat."
Write-Host ""
powershell -ExecutionPolicy Bypass -File .\setup.ps1

Write-Host ""
Write-Host "KORAK 2 od 2: citanje privatnog koda" -ForegroundColor Cyan
Write-Host "Otvaram GitHub stranicu za novi token. Ondje:"
Write-Host "  - Token name: ponovi-testeri"
Write-Host "  - Repository access: Only select repositories -> ponovi"
Write-Host "  - Permissions -> Contents: Read-only"
Write-Host "  - Generate token, pa kopiraj token"
Start-Process "https://github.com/settings/personal-access-tokens/new"
Write-Host ""
Write-Host "Zalijepi token ovdje (nece se vidjeti) i pritisni Enter:"
gh secret set SOURCE_REPO_TOKEN --repo labazanluka/ponovi-testeri

Write-Host ""
Write-Host "Provjera tajni:" -ForegroundColor Cyan
gh secret list --repo labazanluka/ponovi-testeri
Write-Host ""
Write-Host "Gotovo. Javi Claudeu 'gotovo' i on pokrece testere." -ForegroundColor Green
