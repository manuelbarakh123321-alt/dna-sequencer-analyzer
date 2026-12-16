
VALID_BASES = frozenset("ATGC")


def validate_dna(sequence: str) -> bool:
    """
    Check whether a DNA sequence contains only standard DNA bases.
    """
    if not isinstance(sequence, str) or not sequence:
        return False

    sequence = sequence.upper()

    return all(base in VALID_BASES for base in sequence)

def calculate_length(sequence: str) -> int:
    """
    Return the number of nucleotides in a valid DNA sequence.
    """
    if not validate_dna(sequence):
        raise ValueError("Invalid DNA sequence")

    return len(sequence)

def count_nucleotides(sequence: str) -> dict[str, int]:
    """
    Count occurrences of each standard DNA nucleotide.
    """
    if not validate_dna(sequence):
        raise ValueError("Invalid DNA sequence")

    sequence = sequence.upper()

    return {
        base: sequence.count(base)
        for base in "ATGC"
    }

def calculate_gc_content(sequence: str) -> float:
    """
    #Calculate GC content as a percentage.
    """
    if not validate_dna(sequence):
        raise ValueError("Invalid DNA sequence")

    sequence = sequence.upper()

    gc_count = sequence.count("G") + sequence.count("C")

    return (gc_count / len(sequence)) * 100


def calculate_nucleotide_frequency(sequence: str) -> dict[str, float]:
    """
    Calculate the percentage frequency of each DNA nucleotide.
    """
    if not validate_dna(sequence):
        raise ValueError("Invalid DNA sequence")

    sequence = sequence.upper()
    sequence_length = len(sequence)

    return {
        base: (sequence.count(base) / sequence_length) * 100
        for base in "ATGC"
    }
