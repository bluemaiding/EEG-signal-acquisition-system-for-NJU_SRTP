param([string]$InputDoc,[string]$OutputPdf)
$ErrorActionPreference='Stop'
$app=$null
$openedDoc=$null
$startingCount=-1
try {
  $app=New-Object -ComObject 'kwps.Application'
  $startingCount=$app.Documents.Count
  $previousAlerts=$app.DisplayAlerts
  $app.DisplayAlerts=0
  $openedDoc=$app.Documents.Open($InputDoc,$false,$true)
  $openedDoc.ExportAsFixedFormat($OutputPdf,17)
  Write-Output ('EXPORTED '+$OutputPdf)
  Write-Output ('PAGES '+$openedDoc.ComputeStatistics(2))
} finally {
  if($null -ne $openedDoc){$openedDoc.Close(0)}
  if($null -ne $app){
    $app.DisplayAlerts=$previousAlerts
    if($startingCount -eq 0 -and $app.Documents.Count -eq 0){$app.Quit()}
  }
}
