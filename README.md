# BioForge

BioForge is a Python mini-project for analyzing DNA sequences in FASTA format and generating a protein report.

## Modules

1. Parser and Validator: Checks and cleans the FASTA input.
2. Complementary String Generator: Creates the reverse complement of the DNA sequence.
3. ORF Finder and Translator: Finds complete ORFs in the six reading frames and translates them into protein sequences.
4. Weight Calculator: Calculates protein length and molecular weight.
5. Filter and Annotator: Keeps proteins with at least 4 amino acids and a weight between 500 and 200000 Da, and assigns IDs.
6. Report Generator: Sorts proteins by weight and returns the final report.

## How to run

Use Python 3.12 or newer. No external libraries are needed.

```bash
python main.py
```

## Example

Input:

```text
>demo
AGCT NNN ATGAAA GCATTTGGGTAG GTC
```

Expected output after integration:

```text
======= BioForge Analysis Report =======
ID | Length | MW (kDa) | Strand
BFG_001 | 5 | 0.55 | forward
```

## Flowcharts

- [Program flowchart](flowchart-pipeline.png)
- [ORF flowchart](flowcharts/flowchart-orf.png)
