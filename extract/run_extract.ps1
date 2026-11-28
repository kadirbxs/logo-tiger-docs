<#
.SYNOPSIS
  Logo Tiger 3 veritabanindan SALT-OKUNUR sema ve istatistik cikarimi.

.DESCRIPTION
  Yalnizca SELECT sorgulari calistirir (READ UNCOMMITTED / NOLOCK, uretimi kilitlemez).
  Cikti: kod degerleri, kolon doluluk yuzdeleri, kova (bucket) halinde sayilar.
  Isim, tutar, aciklama gibi HICBIR serbest metin veri cikmaz.
  Hicbir ek kurulum gerektirmez (Windows PowerShell 5.1 + .NET SqlClient).

.EXAMPLE
  # Windows kimligi ile:
  .\run_extract.ps1 -Server "SQLSRV01" -Database "TIGER3" -Firm 1 -Period 1
  # SQL kullanicisi ile (parola guvenli sekilde sorulur):
  .\run_extract.ps1 -Server "SQLSRV01" -Database "TIGER3" -Firm 1 -Period 1 -SqlUser "rapor"
  # Sadece sema (hizli, tablo taramasi yok):
  .\run_extract.ps1 -Server "SQLSRV01" -Database "TIGER3" -Firm 1 -Period 1 -SchemaOnly
#>
param(
  [Parameter(Mandatory=$true)][string]$Server,
  [Parameter(Mandatory=$true)][string]$Database,
  [Parameter(Mandatory=$true)][int]$Firm,
  [Parameter(Mandatory=$true)][int]$Period,
  [string]$SqlUser,
  [string]$OutDir = (Join-Path $PSScriptRoot 'out'),
  [int]$QueryTimeoutSec = 0,
  [int]$MaxDistinct = 100,
  [switch]$SchemaOnly,
  [switch]$CombosOnly,
  [switch]$SkipUsage
)

$ErrorActionPreference = 'Stop'
$ScriptVersion = '1.0.0'
$F = '{0:D3}' -f $Firm
$P = '{0:D2}' -f $Period
$FirmPrefix = "LG_${F}_"
$PeriodPrefix = "LG_${F}_${P}_"

# ---------------------------------------------------------------- baglanti
$csb = New-Object System.Data.SqlClient.SqlConnectionStringBuilder
$csb['Data Source'] = $Server
$csb['Initial Catalog'] = $Database
$csb['Application Name'] = 'logo-tiger-docs-extract'
try { $csb['ApplicationIntent'] = 'ReadOnly' } catch { }      # eski .NET surumlerinde yok
try { $csb['TrustServerCertificate'] = $true } catch { }
if ($SqlUser) {
  $csb['User ID'] = $SqlUser
  if ($env:LOGO_SQL_PASSWORD) {
    $csb['Password'] = $env:LOGO_SQL_PASSWORD     # etkilesimsiz calisma icin
  } else {
    $cred = Get-Credential -UserName $SqlUser -Message 'SQL Server parolasi'
    $csb['Password'] = $cred.GetNetworkCredential().Password
  }
} else {
  $csb['Integrated Security'] = $true
}
$conn = New-Object System.Data.SqlClient.SqlConnection $csb.ConnectionString
$conn.Open()

function Invoke-Query([string]$sql) {
  $cmd = $conn.CreateCommand()
  $cmd.CommandTimeout = $QueryTimeoutSec
  $cmd.CommandText = "SET TRANSACTION ISOLATION LEVEL READ UNCOMMITTED; SET NOCOUNT ON;`n" + $sql
  $da = New-Object System.Data.SqlClient.SqlDataAdapter $cmd
  $dt = New-Object System.Data.DataTable
  [void]$da.Fill($dt)
  $rows = New-Object System.Collections.Generic.List[object]
  foreach ($r in $dt.Rows) {
    $o = [ordered]@{}
    foreach ($c in $dt.Columns) {
      $v = $r[$c.ColumnName]
      if ($v -is [System.DBNull]) { $v = $null }
      $o[$c.ColumnName] = $v
    }
    $rows.Add([pscustomobject]$o)
  }
  return ,$rows
}

function Save-Json($obj, [string]$name) {
  $path = Join-Path $OutDir $name
  $json = ConvertTo-Json -InputObject $obj -Depth 8 -Compress
  [System.IO.File]::WriteAllText($path, $json, (New-Object System.Text.UTF8Encoding $false))
  Write-Host ("  -> {0} ({1:N0} KB)" -f $name, ((Get-Item $path).Length / 1KB))
}

function Q([string]$ident) { return '[' + $ident.Replace(']', ']]') + ']' }

function Get-Bucket([long]$n) {
  if ($n -le 0) { return '0' }
  if ($n -lt 10) { return '1-9' }
  if ($n -lt 100) { return '10-99' }
  if ($n -lt 1000) { return '100-999' }
  if ($n -lt 100000) { return '1K-99K' }
  return '100K+'
}

New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
$sw = [System.Diagnostics.Stopwatch]::StartNew()
Write-Host "Logo Tiger cikarimi v$ScriptVersion  firma=$F donem=$P"

# Kapsamdaki tablolar: L_* (sistem), LG_FFF_* (firma), LG_FFF_PP_* (donem).
# Baska donemlerin tablolari (LG_FFF_nn_* , nn<>PP) haric.
$scopeFilter = @"
(t.name LIKE 'L[_]%'
 OR t.name LIKE '${PeriodPrefix}%'
 OR (t.name LIKE '${FirmPrefix}%' AND t.name NOT LIKE '${FirmPrefix}[0-9][0-9][_]%'))
"@

# ---------------------------------------------------------------- 01 sema
Write-Host '[1/4] Sema...'
$tables = Invoke-Query @"
SELECT t.name AS table_name, t.object_id,
       SUM(CASE WHEN p.index_id IN (0,1) THEN p.rows ELSE 0 END) AS row_count
FROM sys.tables t JOIN sys.partitions p ON p.object_id = t.object_id
WHERE $scopeFilter
GROUP BY t.name, t.object_id
ORDER BY t.name
"@
foreach ($t in $tables) { $t | Add-Member row_bucket (Get-Bucket ([long]$t.row_count)); $t.PSObject.Properties.Remove('row_count') }

$columns = Invoke-Query @"
SELECT t.name AS table_name, c.column_id, c.name AS column_name, ty.name AS data_type,
       c.max_length, c.precision, c.scale, c.is_nullable, c.is_identity, c.is_computed,
       dc.definition AS default_definition, c.collation_name
FROM sys.tables t
JOIN sys.columns c ON c.object_id = t.object_id
JOIN sys.types ty ON ty.user_type_id = c.user_type_id
LEFT JOIN sys.default_constraints dc ON dc.object_id = c.default_object_id
WHERE $scopeFilter
ORDER BY t.name, c.column_id
"@

$indexes = Invoke-Query @"
SELECT t.name AS table_name, i.name AS index_name, i.type_desc, i.is_unique, i.is_primary_key,
       ic.key_ordinal, ic.is_included_column, ic.is_descending_key, c.name AS column_name
FROM sys.tables t
JOIN sys.indexes i ON i.object_id = t.object_id AND i.index_id > 0
JOIN sys.index_columns ic ON ic.object_id = i.object_id AND ic.index_id = i.index_id
JOIN sys.columns c ON c.object_id = ic.object_id AND c.column_id = ic.column_id
WHERE $scopeFilter
ORDER BY t.name, i.name, ic.is_included_column, ic.key_ordinal
"@

$fks = Invoke-Query @"
SELECT t.name AS table_name, fk.name AS fk_name, pc.name AS column_name,
       rt.name AS ref_table, rc.name AS ref_column
FROM sys.foreign_keys fk
JOIN sys.tables t ON t.object_id = fk.parent_object_id
JOIN sys.foreign_key_columns fkc ON fkc.constraint_object_id = fk.object_id
JOIN sys.columns pc ON pc.object_id = fkc.parent_object_id AND pc.column_id = fkc.parent_column_id
JOIN sys.tables rt ON rt.object_id = fkc.referenced_object_id
JOIN sys.columns rc ON rc.object_id = fkc.referenced_object_id AND rc.column_id = fkc.referenced_column_id
WHERE $scopeFilter
"@

# Diger nesneler: sadece ad ve tur (tanim/govde alinmaz)
$objects = Invoke-Query @"
SELECT o.name, o.type_desc, OBJECT_NAME(o.parent_object_id) AS parent_name
FROM sys.objects o
WHERE o.type IN ('V','P','FN','IF','TF','TR') AND o.is_ms_shipped = 0
  AND (o.name LIKE 'LV[_]%' OR o.name LIKE 'L[_]%' OR o.name LIKE 'LG[_]%'
       OR OBJECT_NAME(o.parent_object_id) LIKE 'L%')
ORDER BY o.type_desc, o.name
"@

$viewCols = Invoke-Query @"
SELECT v.name AS view_name, c.column_id, c.name AS column_name, ty.name AS data_type
FROM sys.views v
JOIN sys.columns c ON c.object_id = v.object_id
JOIN sys.types ty ON ty.user_type_id = c.user_type_id
WHERE v.name LIKE 'LV[_]${F}[_]%' AND (v.name LIKE 'LV[_]${F}[_]${P}[_]%' OR v.name NOT LIKE 'LV[_]${F}[_][0-9][0-9][_]%')
ORDER BY v.name, c.column_id
"@

$srv = Invoke-Query "SELECT CAST(SERVERPROPERTY('ProductVersion') AS nvarchar(50)) AS product_version, CAST(SERVERPROPERTY('Edition') AS nvarchar(100)) AS edition, DATABASEPROPERTYEX(DB_NAME(),'Collation') AS db_collation, (SELECT compatibility_level FROM sys.databases WHERE name = DB_NAME()) AS compat_level"

# Logo surum bilgisi: YALNIZCA L_CAPIVERS'in sayisal surum kolonlari (baska tablo okunmaz)
$versionInfo = [ordered]@{}
if ($tables | Where-Object { $_.table_name -eq 'L_CAPIVERS' }) {
  try { $versionInfo['L_CAPIVERS'] = Invoke-Query "SELECT FIRMNR, MAJDBVERS, MINDBVERS, RELDBVERS FROM L_CAPIVERS WITH (NOLOCK)" } catch { $versionInfo['L_CAPIVERS'] = "ERR: $($_.Exception.Message)" }
}

if (-not $CombosOnly) { Save-Json ([ordered]@{
  script_version = $ScriptVersion; extracted_at = (Get-Date).ToString('s')
  firm = $F; period = $P; server = $srv; logo_version = $versionInfo
  tables = $tables; columns = $columns; indexes = $indexes; foreign_keys = $fks
  objects = $objects; view_columns = $viewCols
}) '01_schema.json' }

if ($SchemaOnly) { $conn.Close(); Write-Host "Bitti (sadece sema). Sure: $($sw.Elapsed)"; return }

$colsByTable = $columns | Group-Object table_name -AsHashTable -AsString
$tableNames = @($tables | ForEach-Object { $_.table_name })

# ---------------------------------------------------------------- 02 kod degerleri
# (a) Bilinen kombinasyon matrisleri (anlam cozumlemesi icin)
Write-Host '[2/4] Kod kombinasyon matrisleri...'
$combos = @(
  @{ t='STFICHE';  c=@('TRCODE','GRPCODE','IOCODE','CANCELLED') }
  @{ t='STLINE';   c=@('TRCODE','LINETYPE','IOCODE','CANCELLED'); x=@{ HAS_INVOICE='CASE WHEN INVOICEREF>0 THEN 1 ELSE 0 END'; HAS_STFICHE='CASE WHEN STFICHEREF>0 THEN 1 ELSE 0 END'; HAS_ORDER='CASE WHEN ORDTRANSREF>0 THEN 1 ELSE 0 END' } }
  @{ t='INVOICE';  c=@('TRCODE','GRPCODE','CANCELLED') }
  @{ t='ORFICHE';  c=@('TRCODE','STATUS','CANCELLED') }
  @{ t='ORFLINE';  c=@('TRCODE','LINETYPE','CLOSED','STATUS') }
  @{ t='CLFICHE';  c=@('TRCODE','MODULENR','CANCELLED') }
  @{ t='CLFLINE';  c=@('TRCODE','MODULENR','SIGN','CANCELLED'); x=@{ HAS_INVOICE='CASE WHEN SOURCEFREF>0 THEN 1 ELSE 0 END' } }
  @{ t='PAYTRANS'; c=@('MODULENR','TRCODE','SIGN','CARDREF_ZERO'); x=@{ CARDREF_ZERO='CASE WHEN CARDREF=0 THEN 1 ELSE 0 END' } }
  @{ t='EMFICHE';  c=@('TRCODE','MODULENR','CANCELLED') }
  @{ t='EMFLINE';  c=@('TRCODE','MODULENR','SIGN','CANCELLED') }
  @{ t='BNFICHE';  c=@('TRCODE','MODULENR','CANCELLED') }
  @{ t='BNFLINE';  c=@('TRCODE','MODULENR','SIGN','CANCELLED') }
  @{ t='KSLINES';  c=@('TRCODE','SIGN','CANCELLED') }
  @{ t='CSROLL';   c=@('TRCODE','CANCELLED') }
  @{ t='CSTRANS';  c=@('STATNO','DOCODE') }
  @{ t='CSCARD';   c=@('DOC','CURRSTAT') }
  @{ t='ITEMS';    c=@('CARDTYPE','ACTIVE') }
  @{ t='CLCARD';   c=@('CARDTYPE','ACTIVE','ISPERSCOMP','ACCEPTEINV') }
  @{ t='SRVCARD';  c=@('CARDTYPE','ACTIVE') }
  @{ t='EMUHACC';  c=@('ACCTYPE','ACTIVE') }
)
$comboOut = New-Object System.Collections.Generic.List[object]
foreach ($cb in $combos) {
  $tn = $null
  foreach ($pfx in @($PeriodPrefix, $FirmPrefix)) { if ($tableNames -contains ($pfx + $cb.t)) { $tn = $pfx + $cb.t; break } }
  if (-not $tn) { Write-Host "  (yok) $($cb.t)"; continue }
  $have = @($colsByTable[$tn] | ForEach-Object { $_.column_name })
  $exprs = New-Object System.Collections.Generic.List[string]
  $names = New-Object System.Collections.Generic.List[string]
  foreach ($c in $cb.c) {
    if ($cb.x -and $cb.x.ContainsKey($c)) { continue }
    if ($have -contains $c) { $exprs.Add((Q $c)); $names.Add($c) }
  }
  if ($cb.x) { foreach ($k in $cb.x.Keys) {
    $refCol = [regex]::Match($cb.x[$k], '(\w+REF)').Groups[1].Value
    if ($have -contains $refCol) { $exprs.Add("$($cb.x[$k]) AS $k"); $names.Add($k) }
  } }
  if ($names.Count -eq 0) { continue }
  # Not: [A-Z] + IgnoreCase tr-TR kulturunde 'I' harfini eslestirmez (Turkce I sorunu) -> \w kullan
  $grp = ($exprs | ForEach-Object { $_ -creplace '\s+AS\s+\w+$','' }) -join ', '
  $sel = $exprs -join ', '
  try {
    $rows = Invoke-Query "SELECT $sel, COUNT_BIG(*) AS n FROM $(Q $tn) WITH (NOLOCK) GROUP BY $grp"
    foreach ($r in $rows) { $r | Add-Member bucket (Get-Bucket ([long]$r.n)); $r.PSObject.Properties.Remove('n') }
    $comboOut.Add([ordered]@{ table = $tn; columns = $names; rows = $rows })
    Write-Host "  $tn : $($rows.Count) kombinasyon"
  } catch { Write-Warning "  $tn : $($_.Exception.Message)" }
}
Save-Json $comboOut '02a_enum_combos.json'
if ($CombosOnly) { $conn.Close(); Write-Host "Bitti (sadece matrisler). Sure: $($sw.Elapsed)"; return }

# (b) Otomatik: tum tinyint/smallint kolonlarin farkli degerleri (tablo basina tek tarama, GROUPING SETS)
Write-Host '[3/4] Otomatik kod degeri taramasi (tinyint/smallint)...'
$autoOut = New-Object System.Collections.Generic.List[object]
foreach ($tn in $tableNames) {
  $t = $tables | Where-Object { $_.table_name -eq $tn }
  if ($t.row_bucket -eq '0') { continue }
  $cands = @($colsByTable[$tn] | Where-Object { $_.data_type -in @('tinyint','smallint','bit') -and -not $_.is_computed } | ForEach-Object { $_.column_name })
  for ($i = 0; $i -lt $cands.Count; $i += 25) {
    $batch = $cands[$i..([Math]::Min($i+24, $cands.Count-1))]
    $colExpr = ($batch | ForEach-Object { "WHEN GROUPING($(Q $_))=0 THEN '$_'" }) -join ' '
    $valExpr = ($batch | ForEach-Object { "WHEN GROUPING($(Q $_))=0 THEN CAST($(Q $_) AS int)" }) -join ' '
    $sets = ($batch | ForEach-Object { "($(Q $_))" }) -join ','
    $sql = "SELECT CASE $colExpr END AS col, CASE $valExpr END AS val, COUNT_BIG(*) AS n FROM $(Q $tn) WITH (NOLOCK) GROUP BY GROUPING SETS ($sets)"
    try {
      $rows = Invoke-Query $sql
      foreach ($g in ($rows | Group-Object col)) {
        $vals = @($g.Group)
        $entry = [ordered]@{ table = $tn; column = $g.Name; distinct = $vals.Count }
        if ($vals.Count -le $MaxDistinct) {
          $entry.values = @($vals | Sort-Object val | ForEach-Object { [ordered]@{ v = $_.val; b = (Get-Bucket ([long]$_.n)) } })
        }
        $autoOut.Add($entry)
      }
    } catch { Write-Warning "  $tn : $($_.Exception.Message)" }
  }
}
Save-Json $autoOut '02b_enum_auto.json'

# ---------------------------------------------------------------- 04 kolon kullanimi
if (-not $SkipUsage) {
  Write-Host '[4/4] Kolon doluluk oranlari...'
  $usageOut = New-Object System.Collections.Generic.List[object]
  foreach ($tn in $tableNames) {
    $t = $tables | Where-Object { $_.table_name -eq $tn }
    if ($t.row_bucket -eq '0') { continue }
    $cols = @($colsByTable[$tn] | Where-Object { -not $_.is_computed })
    for ($i = 0; $i -lt $cols.Count; $i += 150) {
      $batch = $cols[$i..([Math]::Min($i+149, $cols.Count-1))]
      $parts = New-Object System.Collections.Generic.List[string]
      $k = 0
      foreach ($c in $batch) {
        $q = Q $c.column_name
        switch -Regex ($c.data_type) {
          '^(n?varchar|n?char|n?text|sysname)$' { $cond = "$q IS NOT NULL AND DATALENGTH($q) > 0 AND LTRIM(RTRIM(CAST($q AS nvarchar(4000)))) <> ''" }
          '^(varbinary|binary|image|xml|timestamp|rowversion|sql_variant|geography|geometry|hierarchyid)$' { $cond = "$q IS NOT NULL AND DATALENGTH($q) > 0" }
          '^(datetime|datetime2|date|smalldatetime|datetimeoffset|time|uniqueidentifier)$' { $cond = "$q IS NOT NULL" }
          default { $cond = "$q IS NOT NULL AND $q <> 0" }
        }
        if ($c.data_type -in @('timestamp','rowversion')) { $cond = '1=0' }
        $parts.Add("SUM(CASE WHEN $cond THEN 1 ELSE 0 END) AS c$k")
        $k++
      }
      $sql = "SELECT COUNT_BIG(*) AS total, " + ($parts -join ', ') + " FROM $(Q $tn) WITH (NOLOCK)"
      try {
        $r = (Invoke-Query $sql)[0]
        $total = [double]$r.total
        for ($j = 0; $j -lt $batch.Count; $j++) {
          $filled = [double]$r.("c$j")
          $usageOut.Add([ordered]@{ table = $tn; column = $batch[$j].column_name; pct = [Math]::Round(100.0 * $filled / [Math]::Max($total,1), 1) })
        }
      } catch { Write-Warning "  $tn : $($_.Exception.Message)" }
    }
  }
  Save-Json $usageOut '04_column_usage.json'
}

$conn.Close()
Write-Host "Bitti. Sure: $($sw.Elapsed). Klasoru kopyalayin: $OutDir"
