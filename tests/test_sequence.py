from dna_analyzer.sequence import (
    validate_dna,
    calculate_length,
    count_nucleotides,
    calculate_gc_content,
    calculate_nucleotide_frequency,
)

def test_valid_dna_sequence():
    assert validate_dna("ATGC") is True


def test_lowercase_dna_sequence():
    assert validate_dna("atgc") is True


def test_invalid_dna_sequence():
    assert validate_dna("ATGX") is False


def test_empty_dna_sequence():
    assert validate_dna("") is False

#test cases for calculate_length function
def test_calculate_length():
    assert calculate_length("ATGC") == 4


def test_calculate_length_lowercase():
    assert calculate_length("atgc") == 4


def test_calculate_length_invalid_sequence():
    import pytest

    with pytest.raises(ValueError):
        calculate_length("ATGX")


def test_calculate_length_empty_sequence():
    import pytest

    with pytest.raises(ValueError):
        calculate_length("")
# test cases for count_nucleotides function

def test_count_nucleotides():
    result = count_nucleotides("ATGCGCATTA")

    assert result == {
        "A": 3,
        "T": 3,
        "G": 2,
        "C": 2,
    }


def test_count_nucleotides_lowercase():
    result = count_nucleotides("atgc")

    assert result == {
        "A": 1,
        "T": 1,
        "G": 1,
        "C": 1,
    }


def test_count_nucleotides_missing_bases():
    result = count_nucleotides("AAAA")

    assert result == {
        "A": 4,
        "T": 0,
        "G": 0,
        "C": 0,
    }


def test_count_nucleotides_invalid_sequence():
    import pytest

    with pytest.raises(ValueError):
        count_nucleotides("ATGX")


# test cases for calculate_gc_content function
def test_gc_content():
    assert calculate_gc_content("ATGC") == 50.0


def test_gc_content_zero_percent():
    assert calculate_gc_content("AAAA") == 0.0


def test_gc_content_one_hundred_percent():
    assert calculate_gc_content("GGCC") == 100.0


def test_gc_content_invalid_sequence():
    import pytest

    with pytest.raises(ValueError):
        calculate_gc_content("ATGX")

# test cases for calculate_nucleotide_frequency function
def test_nucleotide_frequency():
    result = calculate_nucleotide_frequency("ATGC")

    assert result == {
        "A": 25.0,
        "T": 25.0,
        "G": 25.0,
        "C": 25.0,
    }


def test_nucleotide_frequency_unequal_distribution():
    result = calculate_nucleotide_frequency("AAAAATGC")

    assert result == {
        "A": 62.5,
        "T": 12.5,
        "G": 12.5,
        "C": 12.5,
    }


def test_nucleotide_frequency_lowercase():
    result = calculate_nucleotide_frequency("atgc")

    assert result == {
        "A": 25.0,
        "T": 25.0,
        "G": 25.0,
        "C": 25.0,
    }


def test_nucleotide_frequency_invalid_sequence():
    import pytest

    with pytest.raises(ValueError):
        calculate_nucleotide_frequency("ATGX")


