param([string[]]$files)
$w = New-Object -ComObject Word.Application; $w.Visible = $false; $w.DisplayAlerts = 0
try { foreach ($f in $files -split ',') { $d = $w.Documents.Open($f); foreach ($t in $d.TablesOfContents) { $t.Update() }; $d.Save(); $d.ExportAsFixedFormat(($f -replace '\.docx$', '.pdf'), 17, $false, 0, 0, 0, 0, 0, $true, $true, 1); "$([IO.Path]::GetFileName($f)) $($d.ComputeStatistics(2))"; $d.Close(0) } } finally { $w.Quit(); [Runtime.InteropServices.Marshal]::ReleaseComObject($w) | Out-Null }
