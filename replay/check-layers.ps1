param([string]$Python='python')
Set-Location $PSScriptRoot/..
$ErrorActionPreference='Stop';$PSNativeCommandUseErrorActionPreference=$true
node --max-old-space-size=96 tools/verify-revision.cjs
Set-Location evidence/prior
node --max-old-space-size=96 VERIFY-ENDGAME.mjs
& $Python -I -B verify-pure-two-bundle-corridors.py check PURE-TWO-BUNDLE-WITNESSES.jsonl.gz ignored
& $Python -I -B verify-inward-local-gain-seven-redteam.py
& $Python -I -B verify-finite-long-arm-parity.py
$ErrorActionPreference="Stop";$PSNativeCommandUseErrorActionPreference=$true
foreach($name in 'rank5-census','rank6-amplification','rank6-order32','rank6-order31-tau4','rank6-small-census'){& $Python -I -B "verify-$name.py"}
foreach($size in 28,29,30){& $Python -I -B verify-rank6-trace-certificate.py $size}
$ErrorActionPreference="Stop";$PSNativeCommandUseErrorActionPreference=$true
node ../../replay/rank6-order31-tau3.cjs
& $Python -I -B verify-four-edge-remainder.py ../../replay/four-edge-residual.txt
& $Python -I -B verify-six-edge-rank-envelope.py
& $Python -I -B verify-six-edge-uniform-bands.py
node ../../replay/mixed-literal.cjs
foreach ($name in 'inward-visible-bridge-amplification','inward-marked-arm-polynomial','two-four-sparse-bands','pure-two-literal-balanced','pure-two-physical-bundles','pure-two-partition-audit') { Write-Output $name; & $Python -I -B "verify-$name.py" }
