# Verification record · v1.1.0 · 12 December 2026

The ordered proof index is [Chapter 03](manuscript/03-INPUTS-AND-REPLAY.md). The revision uses the supporting evidence of v1 with two local amendments listed in the [README](README.md). Historical status statements concern the files at the dates they were written. This edition adds an independent broad replay and the checks below. It makes no claim that every historical executable was rebuilt or that the mathematical reductions have a machine-checked proof.

## Reproduction

Run in a disposable extracted copy from its root using PowerShell 7.7 with .NET, Python 3.12 and Node 24, as used for this edition. Keep assertions enabled. Use a fresh PowerShell process for the C# check. The four-edge program needs a new, unused output path. The Python checkers use the standard library in verification mode.

~~~powershell
python -I -B replay/check-bridge.py
python -I -B replay/check-covers.py
pwsh -NoProfile -File replay/check-broad.ps1
pwsh -NoProfile -File replay/check-layers.ps1 -Python python
pwsh -NoProfile -File replay/check-long.ps1 -Python python
node replay/four-edge-scan.cjs new-four.txt
if (Compare-Object (Get-Content new-four.txt) (Get-Content replay/four-edge-residual.txt) -SyncWindow 0) { throw 'interval mismatch' }
~~~

To verify file integrity from the root, run the following command.

~~~powershell
Get-Content SHA256SUMS.txt | ForEach-Object { if ((Get-FileHash -LiteralPath $_.Substring(66) -Algorithm SHA256).Hash -ne $_.Substring(0,64)) { throw $_ } }
~~~

## Results and limitations

- The revised shortened-bridge argument is analytic. The independent physical control in check-bridge.py finds 28,296 rank-five objects for the 26-vertex example with minimum independent domination number 10. The two traces each have weight 13. For bridge orders 3 through 20 the code checks 142,054 configurations retaining the far hub. There are 160 cases of no surplus when the new point would be available and 187 combined deficits. The physical flag test at order 13 makes 348,344 projected opponent comparisons. These finite controls do not establish the general lemma.
- The adjacent mixed-arm example has 36 independent pairs with both marked leaves forbidden. Multiplying unrestricted side factors gives 37. The analogous pure two-edge control gives 21 versus 22.
- The small-board counts for four through eight internal bridge vertices are 28, 105, 364, 3,724 and 30,324 maximal intersecting families. The high-rank corner covers 6,340 scalar cases. For the critical pure shape (2,5,19,7), the minimum singleton reserve across thirteen middle positions is 56,160 against an excess of 2,034.
- The rank-five census leaves two 24-vertex shapes. The independent Python implementation uses augmenting paths to produce and validate disjoint pairs for all 552 two-point covers. Its actual maximum stars are 3,962 and 3,935. The rank-six trace certificates at orders 28, 29 and 30 cover 3, 29 and 136 trees. The independent Node program verifies 6,324,465 marked three-cover cases on 469 trees of order 31. The four-cover calculation gives 53,115 below 53,130. The order-32 and amplification tests are also included.
- The independent mixed-arm computation covers 7,068 side factors and 4,984,752 increments. The four-edge scan tests 326,612 intervals and exports 200 for exact treatment. Its output matches the stored list, and the residual checker evaluates 3,471 coefficient cases in 2,048 expanded intervals with zero failures. The label “failed” in the first-pass log counts intervals sent to that second check. The six-edge envelope checks 50,872 profiles. See [layer output](replay/layers.log), [four-edge output](replay/four.log) and [long-bridge output](replay/long.log) for the other controls.
- The independent C# implementation recalculates the entire residual pure-two scan for 4 through 60 arms. It compares both complete outputs with the supplied reference files. It generates path rows by integer recurrence and stores their leading 53 bits at a common power-of-two scale per bridge band. The scale cancels from ratios. The code checks normal endpoint terms on the path slices and finite sums. Unimodality of the nonzero path coefficients follows from the decreasing consecutive ratio \((n+1-2k)(n-2k)/((k+1)(n+1-k))\). Truncation costs less than \(2^{-52}\) in relative error at input, within the outward rounding margin of Chapter 06. Positive sums and products precede integer interval comparisons. The C# replay is an alternative implementation of the scanner, not a compilation of the C++ file.
- There are 1,461,264 reflected residual shapes and 29,609,602 rank entries. The broad pass covers 29,604,442 entries. The residual 1,884 exported bands contain 5,160 entries. The exact reader verifies 1,882 bundle rows and 4 raw rows. The independent partition audit also runs 2,080 sampled exact controls. The domain check by itself does not verify the Hall inequalities. Physical inverse bounds, the analytic exits and the terminal comparison remain essential proof inputs.

The replay uses archived witnesses rather than re-running the numerical optimization that found them. It uses independent implementations for the rank-five matching, the order-31 three-cover computation and the broad and mixed scans. Earlier exploratory checks that are not inputs to the ordered proof are not release prerequisites. No peer review, Lean verification or claim of priority is implied.
