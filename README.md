GenBank, the world's public database of DNA sequences, has doubled in size on average every two years since 1982, fast until about 2002, slowly until 2020 and fast again since. Its earliest release in NCBI's statistics, in December 1982, held 680,000 bases; the release of December 2026 held 10 trillion, and the separate collection of whole-genome shotgun (WGS) sequencing projects another 57 trillion. This dataset gives the number of bases and sequences in every GenBank release since 1982, from the National Center for Biotechnology Information (NCBI).

## What stands out

- **Growth has sped up again**: GenBank grew fourteenfold between December 2020 (0.7 trillion bases) and December 2026 (10 trillion), much faster than in the decade before.
- **Records have grown longer, not just more numerous**: the number of sequences rose only by about a fifth over those six years, from 221 million to 271 million, so the average record grew from about 3,300 bases to 37,000.
- **Most sequence data now sits outside traditional GenBank**: the WGS collection, started in 2002, is nearly six times as large.

## Data

- `data/genbank-releases.csv`: one row per GenBank release, from release 3 in December 1982: the release number and month, the bases and sequence records in the traditional GenBank divisions, and the bases and records in WGS projects (from 2002).

A base is one letter of DNA or RNA sequence (A, C, G, T or U). The counts are NCBI's own statistics for each release; GenBank shares data daily with its partners in Europe (ENA) and Japan (DDBJ), so the same sequences are also held there. Some data, such as the raw reads in the Sequence Read Archive, is not counted here.

## Source and licence

National Center for Biotechnology Information, US National Library of Medicine, [GenBank and WGS Statistics](https://www.ncbi.nlm.nih.gov/genbank/statistics/). A work of the US federal government, in the public domain in the US; NCBI places no restrictions on the use of its statistics ([policies](https://www.ncbi.nlm.nih.gov/home/about/policies/)). This package is also dedicated to the public domain. Please credit NCBI GenBank.

## Upkeep

Updated monthly. A GitHub Actions job reads the NCBI statistics page each month, rebuilds the file with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. NCBI makes a new release every two months.
