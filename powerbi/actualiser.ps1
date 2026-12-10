# Actualise le modele de Power BI Desktop ouvert sur powerbi/Feux.pbip, sans cliquer,
# puis evalue chaque mesure du modele pour reperer une erreur.
# Usage (Windows PowerShell, Feux.pbip deja ouvert) :  powershell -File powerbi/actualiser.ps1
$ErrorActionPreference = 'Stop'
$ici = Split-Path -Parent $MyInvocation.MyCommand.Path

# Client ADOMD livre avec Power BI Desktop (copie hors de WindowsApps pour pouvoir le charger)
$pkg = (Get-AppxPackage *PowerBIDesktop*).InstallLocation
$bin = if ($pkg) { "$pkg\bin" } else { "$env:ProgramFiles\Microsoft Power BI Desktop\bin" }
$dll = Join-Path $env:TEMP 'Microsoft.PowerBI.AdomdClient.dll'
Copy-Item "$bin\Microsoft.PowerBI.AdomdClient.dll" $dll -Force
try { Add-Type -Path $dll } catch { }   # certains types annexes ne se chargent pas : sans effet ici

# Moteur local de la fenetre Power BI « Feux » (et non d'une autre fenetre Power BI ouverte)
$pbi = Get-Process PBIDesktop | Where-Object { $_.MainWindowTitle -like 'Feux*' } | Select-Object -First 1
$enfant = Get-CimInstance Win32_Process -Filter "Name='msmdsrv.exe'" |
    Where-Object { $pbi -and $_.ParentProcessId -eq $pbi.Id } | Select-Object -First 1
$as = if ($enfant) { Get-Process -Id $enfant.ProcessId }
      else { Get-Process msmdsrv | Sort-Object StartTime -Descending | Select-Object -First 1 }
$port = (Get-NetTCPConnection -OwningProcess $as.Id -State Listen | Select-Object -First 1).LocalPort
$cn = New-Object Microsoft.AnalysisServices.AdomdClient.AdomdConnection("Data Source=localhost:$port")
$cn.Open()
$cmd = $cn.CreateCommand()
$cmd.CommandText = 'SELECT [CATALOG_NAME] FROM $SYSTEM.DBSCHEMA_CATALOGS'
function Lire-Valeur($c) { $r = $c.ExecuteReader(); try { [void]$r.Read(); $r.GetValue(0) } finally { $r.Close() } }
$db = Lire-Valeur $cmd

$cmd.CommandTimeout = 600
$cmd.CommandText = '{"refresh":{"type":"full","objects":[{"database":"' + $db + '"}]}}'
[void]$cmd.ExecuteNonQuery()
Write-Output "Actualisation terminee (port $port)."

$model = Get-Content "$ici\Feux.SemanticModel\model.bim" -Raw -Encoding UTF8 | ConvertFrom-Json
$erreurs = 0
foreach ($t in $model.model.tables) {
    foreach ($m in $t.measures) {
        $cmd.CommandText = "EVALUATE ROW(""v"", [$($m.name)])"
        try { $v = Lire-Valeur $cmd; Write-Output ("  {0,-45} {1}" -f $m.name, $v) }
        catch { $erreurs++; Write-Output "  ERREUR $($m.name) : $($_.Exception.Message)" }
    }
}
$cn.Close()
if ($erreurs) { exit 1 }
