Set-Location $PSScriptRoot/..
$ErrorActionPreference='Stop'
$src=Get-Content replay/BroadReplay.cs -Raw -Encoding utf8
$src=$src.Replace('new StreamWriter(Path.Combine(directory, $"broad-export-{first}-{last}.txt"))','new StringWriter()').Replace('new StreamWriter(Path.Combine(directory, $"broad-counts-{first}-{last}.log"))','new StringWriter()').Replace('Console.WriteLine(line);','').Replace('total.Shapes}");','total.Shapes}"); Check(output.ToString()==File.ReadAllText(Path.Combine(directory,"broad-export-4-60.txt")),"exports"); Check(counts.ToString()==File.ReadAllText(Path.Combine(directory,"broad-counts-4-60.log")),"counts"); Console.WriteLine("both equal");')
Add-Type -TypeDefinition $src -CompilerOptions '/optimize+'
[BroadReplay]::Run(4,60,(Resolve-Path replay).Path)
