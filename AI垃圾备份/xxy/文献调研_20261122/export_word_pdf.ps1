$ErrorActionPreference='Stop'
$docPath='D:\Desktop\知识库\03 项目\姜乃卓大创\文献调研\xxy\脑电采集系统政策与ADS1299成熟案例文献综述.docx'
$pdfPath='D:\Desktop\知识库\03 项目\姜乃卓大创\GPT中间产物\文献调研_20261122\综述排版检查.pdf'
$app=$null
$doc=$null
try {
 $app=New-Object -ComObject 'kwps.Application'
 $app.Visible=$false
 $app.DisplayAlerts=0
 $doc=$app.Documents.Open($docPath,$false,$true)
 $doc.ExportAsFixedFormat($pdfPath,17)
 Write-Output ('EXPORTED '+$pdfPath)
 Write-Output ('PAGES '+$doc.ComputeStatistics(2))
} finally {
 if($null -ne $doc){$doc.Close(0)}
 if($null -ne $app){$app.Quit()}
}
