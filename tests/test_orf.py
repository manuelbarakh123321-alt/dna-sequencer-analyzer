import pytest
from dna_analyzer.orf import (
    find_orfs,
    find_orfs_both_strands,
    reverse_complement,
)


def test_find_orfs_complete():
    result = find_orfs("ATGAAATAA")

    assert result == [
        {
            "start": 0,
            "end": 9,
            "sequence": "ATGAAATAA",
            "strand": "+",
        }
    ]


def test_find_orfs_without_stop():
    assert find_orfs("ATGAAA") == []


def test_find_orfs_two_complete_orfs():
    assert find_orfs("ATGAAATAAATGCCCTAG") == [
        {"start": 0, "end": 9, "sequence": "ATGAAATAA", "strand": "+"},
        {"start": 9, "end": 18, "sequence": "ATGCCCTAG", "strand": "+"},
    ]


def test_find_orfs_without_start():
    assert find_orfs("AAATAACCC") == []


def test_find_orfs_lowercase():
    assert find_orfs("atgaaataa") == [
        {
            "start": 0,
            "end": 9,
            "sequence": "ATGAAATAA",
            "strand": "+",
        }
    ]


def test_reverse_complement():
    assert reverse_complement("ATGC") == "GCAT"


def test_reverse_complement_lowercase():
    assert reverse_complement("atgc") == "GCAT"


def test_find_orfs_both_strands_forward():
    sequence = "ATGAAATAG"

    result = find_orfs_both_strands(sequence)

    assert len(result) == 1
    assert result[0]["start"] == 0
    assert result[0]["end"] == 9
    assert result[0]["strand"] == "+"


def test_find_orfs_both_strands_reverse():
    sequence = "TTATTTCAT"

    result = find_orfs_both_strands(sequence)

    assert len(result) == 1
    assert result[0]["start"] == 0
    assert result[0]["end"] == 9
    assert result[0]["strand"] == "-"


def test_find_orfs_both_strands_reverse_coordinates():
    sequence = "GGGCTATTTCATGGG"

    result = find_orfs_both_strands(sequence)

    reverse_orfs = [
        orf for orf in result
        if orf["strand"] == "-"
    ]

    assert len(reverse_orfs) == 1
    assert reverse_orfs[0]["start"] == 3
    assert reverse_orfs[0]["end"] == 12


def test_find_orfs_both_strands_detects_both():
    sequence = "ATGAAATAACCCGGGCTATTTCATGGG"

    result = find_orfs_both_strands(sequence)

    strands = {orf["strand"] for orf in result}

    assert "+" in strands
    assert "-" in strands


def test_find_orfs_invalid_strand():
    with pytest.raises(ValueError, match="strand must be"):
        find_orfs("ATGAAATAA", strand="X")