#Requires -Version 7.0
param([Parameter(Mandatory)][string]$Model,[Parameter(Mandatory)][string]$Output,[string]$Artwork,[double]$TopRoll=0,[double]$BottomRoll=0,[string]$Blender="blender",[string]$FFmpeg="ffmpeg")
$ErrorActionPreference='Stop'
$modelPath=(Resolve-Path -LiteralPath $Model).Path
if(Test-Path -LiteralPath $Output){throw 'Output must be a fresh directory'}
$inputs=@($modelPath)
if($Artwork){$inputs+= (Resolve-Path -LiteralPath $Artwork).Path}
$before=@($inputs | ForEach-Object {Get-FileHash -LiteralPath $_ -Algorithm SHA256 | Select-Object Path,Hash})
$renderer=Join-Path $PSScriptRoot "render.py"
$b=(Get-Command $Blender -CommandType Application -ErrorAction Stop).Source
$ff=(Get-Command $FFmpeg -CommandType Application -ErrorAction Stop).Source
foreach($p in @($renderer,$b,$ff)){if(!(Test-Path -LiteralPath $p)){throw "Missing dependency: $p"}}
$out=(New-Item -ItemType Directory -Path $Output).FullName
$before | ConvertTo-Json -AsArray | Set-Content "$out/input-before.json" -Encoding utf8
& $b -b -t 4 --disable-autoexec $modelPath --python-exit-code 1 -P "$PSScriptRoot/run_blender.py" -- $renderer "$out/frames" $TopRoll $BottomRoll *> "$out/render.log"
if($LASTEXITCODE){throw "Blender failed. See $out/render.log"}
for($i=0;$i -lt 288;$i++){if(!(Test-Path -LiteralPath ("$out/frames/frame_{0:D4}.png" -f $i))){throw "Missing frame $i"}}
$f="$out/待核对_1080p.mp4"
& $ff -v error -xerror -n -framerate 24 -start_number 0 -i "$out/frames/frame_%04d.png" -frames:v 288 -c:v libx264 -pix_fmt yuv420p -movflags +faststart $f
if($LASTEXITCODE){throw 'Encoding failed'}
& $ff -hide_banner -xerror -i $f -f null NUL 2>&1 | Set-Content "$out/decode.log"
if($LASTEXITCODE -or !(Select-String "$out/decode.log" -Pattern '1920x1080' -Quiet) -or !(Select-String "$out/decode.log" -Pattern 'frame=\s*288' -Quiet)){throw 'Video verification failed'}
$after=@($inputs | ForEach-Object {Get-FileHash -LiteralPath $_ -Algorithm SHA256 | Select-Object Path,Hash})
$after | ConvertTo-Json -AsArray | Set-Content "$out/input-after.json" -Encoding utf8
for($i=0;$i -lt $before.Count;$i++){if($before[$i].Hash -ne $after[$i].Hash){throw 'Input changed'}}
Copy-Item "$out/frames/frame_0180.png" "$out/顶盖核对.png"
Copy-Item "$out/frames/frame_0252.png" "$out/底面核对.png"
@{status='awaiting_visual_review';frames=288;fps=24;width=1920;height=1080;source_unchanged=$true;top_roll=$TopRoll;bottom_roll=$BottomRoll;renderer_sha256=(Get-FileHash $renderer).Hash;video_sha256=(Get-FileHash $f).Hash} | ConvertTo-Json | Set-Content "$out/verification.json" -Encoding utf8
Write-Output "Review top and bottom frames before promoting $f"
