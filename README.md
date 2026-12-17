# Two-branch-vertex trees and the non-strict Holroyd–Talbot bound

**thriller1982** · [ORCID 0009-0005-9968-512X](https://orcid.org/0009-0005-9968-512X) · [Figshare record](https://doi.org/10.6084/m9.figshare.35275720)

**v1.1.0 · 12 December 2026** · Research preprint

[English paper](paper/Two-branch-trees-EN.pdf) · [中文论文](paper/Two-branch-trees-ZH.pdf) · [Proof supplements](manuscript/MANUSCRIPT.md) · [Case and certificate index](manuscript/03-INPUTS-AND-REPLAY.md) · [Verification record](BUILD-RESULTS.md)

We give a computer-assisted proof of the non-strict Holroyd–Talbot inequality for finite trees with exactly two branch vertices and arbitrary positive arm lengths, including the boundary rank. The comparison is with the largest star over all actual vertices. The accompanying proof supplements and finite certificates are part of the argument.

## Revision

The theorem and its range are unchanged. The v1 argument for erasing a bridge point next to a side with a short leaf counted an extra position relative to the wrong path budget. [Chapter 01F](manuscript/01-REAL-EXCHANGES.md) and [Checkpoint §17](evidence/prior/CHECKPOINT.md) now bound the combined deficit after the additional exclusion. The critical rank-five example shows why the correction matters. We also [restrict the mixed two/four product](evidence/prior/MIXED-TWO-FOUR-REAL-LITERAL-BALANCED.md) to nonadjacent hubs, give the subtraction for adjacent hubs and spell out the common weighted comparison in [Chapter 02E](manuscript/02-SWEEP-AND-TERMINAL.md).

The two PDFs have corresponding sections. Both rely on the same detailed supplements. The English and Chinese XeLaTeX sources are under paper. The prior directory contains historical research notes, including earlier partial results and superseded routes. Follow the ordered proof index for the inputs to this edition. The original v1 archive remains separate.

## 中文说明

本版修订一边臂分支的缩桥计数，先合并缩短路径与禁添点的损失，再决定是否返还桥端点。另补混合二、四边臂的相邻中心计数和终局统一权重说明。主定理及适用范围不变。两份正文共用同一套分支证明、证书与复现记录。查阅时请按第 03 章顺序使用历史材料。

This preprint has not been peer reviewed or formally verified. AI tools assisted exploration, drafting and checking. [Text and documentation](LICENSE-DOCS.md) are CC BY 4.0. [Code](LICENSE) is MIT. See [citation metadata](CITATION.cff) and [SHA-256 checksums](SHA256SUMS.txt).
