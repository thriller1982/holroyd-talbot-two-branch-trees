param([string]$Python='python')
$ErrorActionPreference='Stop'
$PSNativeCommandUseErrorActionPreference=$true
Set-Location $PSScriptRoot/../evidence/prior
foreach($lo in 4,26,46){
  $hi=if($lo -eq 4){25}elseif($lo -eq 26){45}else{60}
  & $Python -I -B verify-pure-two-long-seven.py 7 $lo $hi
  & $Python -I -B verify-pure-two-long-corridor.py 8 $lo $hi
}
