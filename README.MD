# DNA Sequence Analyzer

A Python-based bioinformatics project for analyzing DNA sequences, processing FASTA files, and identifying Open Reading Frames (ORFs) on both DNA strands.

This project demonstrates fundamental bioinformatics concepts through modular Python implementation and automated testing.

## Project Objectives

The main objectives are to:

- Apply basic computational methods to DNA sequence analysis.
- Understand nucleotide composition and GC content.
- Process biological sequence data in FASTA format.
- Identify potential coding regions on forward and reverse DNA strands.
- Develop reliable and testable bioinformatics software.

## Features

### 1. DNA Sequence Analysis

- Validate DNA sequences containing standard nucleotides (A, T, G, C).
- Calculate sequence length.
- Count nucleotide occurrences.
- Calculate nucleotide frequency as a percentage.
- Calculate GC content as a percentage.

### 2. FASTA File Processing

- Parse FASTA files.
- Support multiple sequence records in one file.
- Extract sequence identifiers and descriptions.
- Validate DNA sequences from FASTA records.
- Analyze multiple DNA sequences in a single operation.

### 3. Open Reading Frame (ORF) Detection

- Identify start codons (`ATG`).
- Identify stop codons (`TAA`, `TAG`, `TGA`).
- Detect ORFs on the forward strand.
- Generate reverse-complement sequences.
- Detect ORFs on both forward and reverse strands.
- Convert reverse-strand coordinates to the original DNA reference coordinate system.

## Project Structure

```text
dna-sequencer-analyzer/
├── src/
│   └── dna_analyzer/
│       ├── __init__.py
│       ├── sequence.py
│       ├── fasta.py
│       ├── analysis.py
│       └── orf.py
├── tests/
│   ├── test_sequence.py
│   ├── test_fasta.py
│   ├── test_analysis.py
│   └── test_orf.py
├── pyproject.toml
└── README.md
```

## Technologies

- Python 3.13
- pytest
- Git
- GitHub

## Getting Started

### Prerequisites

- Python 3.13 or compatible Python version.
- Git.

### Clone the Repository

```bash
git clone https://github.com/manuelbarakh123321-alt/dna-sequencer-analyzer.git
cd dna-sequencer-analyzer
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Install Testing Dependency

```bash
python -m pip install pytest
```

The project uses a `src` directory layout. The existing pytest configuration makes the source package available during testing.

## Usage

Run the following examples from the project root directory.

Set the source directory as the Python module search path:

$env:PYTHONPATH = "src"

### 1. Analyze a DNA Sequence

```python
from dna_analyzer.analysis import analyze_sequence

sequence = "ATGCGTACGTAA"

result = analyze_sequence(sequence)

print(result)
```

The analysis returns:

- Original normalized DNA sequence.
- Sequence length.
- Nucleotide counts.
- GC content.
- Nucleotide frequencies.

### 2. Analyze a FASTA File

Example FASTA file (`example.fasta`):

```text
>sequence_1 Example DNA sequence
ATGCGTACGTAA
>sequence_2 Another DNA sequence
ATGAAATAG
```

Run the analysis:

```python
from dna_analyzer.analysis import analyze_fasta

results = analyze_fasta("example.fasta")

for result in results:
    print(result)
```

Each record contains its sequence identifier, the complete FASTA header text after the > character, and sequence analysis results.

### 3. Detect ORFs on Both DNA Strands

```python
from dna_analyzer.orf import find_orfs_both_strands

sequence = "ATGAAATAA"

orfs = find_orfs_both_strands(sequence)

for orf in orfs:
    print(orf)
```

Each detected ORF contains:

- `start`: Start coordinate.
- `end`: Exclusive end coordinate.
- `sequence`: ORF nucleotide sequence.
- `strand`: DNA strand (`+` or `-`).

## ORF Detection Method

The ORF detection algorithm searches for a start codon (`ATG`) and the first in-frame stop codon (`TAA`, `TAG`, or `TGA`).

The algorithm:

1. Scans the DNA sequence for start codons.
2. Searches downstream in the same reading frame for a stop codon.
3. Records the ORF when a stop codon is found.
4. Generates the reverse complement of the original sequence.
5. Repeats the ORF search on the reverse-complement sequence.
6. Converts reverse-strand coordinates back to the original sequence coordinate system.

### Coordinate Convention

Coordinates use zero-based indexing and half-open intervals:

`[start, end)`

The start position is included, while the end position is excluded.

For reverse-strand ORFs, the reported coordinates refer to the original DNA reference sequence. The ORF sequence itself remains in its coding-strand 5′ to 3′ orientation.

## Running Tests

Run all automated tests:

```bash
python -m pytest -v
```

The test suite covers:

- DNA sequence validation.
- Sequence length and nucleotide composition.
- GC content and nucleotide frequency.
- FASTA parsing.
- Multiple sequence analysis.
- Reverse-complement generation.
- ORF detection on both strands.
- Reverse-strand coordinate conversion.
- Invalid strand handling.

Latest verified test result: **44 tests passed**.

## Scope and Limitations

- Only standard DNA nucleotides (`A`, `T`, `G`, `C`) are supported.
- Ambiguous nucleotide symbols such as `N` are not currently supported.
- ORF detection uses `ATG` as the start codon and `TAA`, `TAG`, and `TGA` as stop codons.
- The current implementation does not translate ORFs into amino acid sequences.
- ORF detection identifies candidate coding regions; it does not establish that a region is a functional gene.
- The current implementation does not perform biological annotation or gene prediction.

## Future Improvements

Potential future developments include:

- Translation of ORFs into amino acid sequences.
- Support for ambiguous nucleotide symbols.
- Additional sequence analysis methods.
- Biological annotation and visualization.
- Performance improvements for larger sequence datasets.
