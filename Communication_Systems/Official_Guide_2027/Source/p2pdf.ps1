param([string]$files)
$a = New-Object -ComObject PowerPoint.Application; $n0 = $a.Presentations.Count
try { foreach ($f in $files -split ',') { $p = $a.Presentations.Open($f, -1, 0, 0); $p.SaveAs(($f -replace '\.pptx$', '.pdf'), 32); "$([IO.Path]::GetFileName($f)) slides=$($p.Slides.Count) sections=$($p.SectionProperties.Count) clicks=$(($p.Slides | % { $_.TimeLine.MainSequence.Count } | Measure-Object -Sum).Sum)"; $p.Close() } } finally { if ($n0 -eq 0 -and $a.Presentations.Count -eq 0) { $a.Quit() }; [Runtime.InteropServices.Marshal]::ReleaseComObject($a) | Out-Null }
