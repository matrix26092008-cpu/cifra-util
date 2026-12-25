# Arranca el ejecutable compilado, comprueba que sigue vivo con ventana y guarda una captura.
$ErrorActionPreference = 'Stop'
$exe = Resolve-Path 'src-tauri/target/release/nexus-boost.exe'
$p = Start-Process $exe -PassThru
Start-Sleep 20
$p.Refresh()
if ($p.HasExited) { throw "La aplicación se cerró con código $($p.ExitCode)" }
if ($p.MainWindowTitle -ne 'NEXUS BOOST') { throw "Ventana inesperada: '$($p.MainWindowTitle)'" }
$cpu0 = $p.TotalProcessorTime.TotalSeconds
Start-Sleep 10
$p.Refresh()
"Memoria del proceso principal: {0:N0} MB" -f ($p.WorkingSet64 / 1MB)
"CPU en 10 s: {0:N2} s" -f ($p.TotalProcessorTime.TotalSeconds - $cpu0)
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
$b = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
$bmp = New-Object System.Drawing.Bitmap $b.Width, $b.Height
[System.Drawing.Graphics]::FromImage($bmp).CopyFromScreen($b.Location, [System.Drawing.Point]::Empty, $b.Size)
$bmp.Save((Join-Path (Get-Location) 'captura.png'))
$p.CloseMainWindow() | Out-Null
if (-not $p.WaitForExit(15000)) { throw 'La aplicación no se cerró de forma ordenada' }
"Cierre ordenado con código $($p.ExitCode)"
exit $p.ExitCode
