
from dna_analyzer.sequence import (
    validate_dna,
    calculate_length,
    count_nucleotides,
    calculate_gc_content,
    calculate_nucleotide_frequency,
)

from dna_analyzer.fasta import parse_fasta


def analyze_sequence(sequence: str) -> dict:
    """
    Perform a complete basic analysis of a DNA sequence.
    """

    if not validate_dna(sequence):
        raise ValueError("Invalid DNA sequence")

    sequence = sequence.upper()

    return {
        "sequence": sequence,
        "length": calculate_length(sequence),
        "nucleotide_counts": count_nucleotides(sequence),
        "gc_content": calculate_gc_content(sequence),
        "nucleotide_frequency": calculate_nucleotide_frequency(sequence),
    }


def analyze_fasta(file_path: str) -> list[dict]:
    """
    Analyze all DNA sequences in a FASTA file.
    """

    records = parse_fasta(file_path)

    results = []

    for record in records:
        sequence_analysis = analyze_sequence(
            record["sequence"]
        )

        result = {
            "id": record["id"],
            "description": record["description"],
            **sequence_analysis,
        }

        results.append(result)

    return results
