
import pytest

from dna_analyzer.analysis import analyze_sequence
from dna_analyzer.analysis import analyze_fasta

def test_analyze_sequence():
    result = analyze_sequence("ATGC")

    assert result == {
        "sequence": "ATGC",
        "length": 4,
        "nucleotide_counts": {
            "A": 1,
            "T": 1,
            "G": 1,
            "C": 1,
        },
        "gc_content": 50.0,
        "nucleotide_frequency": {
            "A": 25.0,
            "T": 25.0,
            "G": 25.0,
            "C": 25.0,
        },
    }


def test_analyze_sequence_lowercase():
    result = analyze_sequence("atgc")

    assert result["sequence"] == "ATGC"


def test_analyze_sequence_invalid():
    with pytest.raises(ValueError):
        analyze_sequence("ATGX")


def test_analyze_sequence_empty():
    with pytest.raises(ValueError):
        analyze_sequence("")



def test_analyze_fasta_multiple_sequences(tmp_path):
    fasta_file = tmp_path / "multiple.fasta"

    fasta_file.write_text(
        ">seq_01 Human gene\n"
        "ATGCGCTA\n"
        ">seq_02 Mouse gene\n"
        "GGCC\n"
    )

    results = analyze_fasta(fasta_file)

    assert len(results) == 2

    assert results[0]["id"] == "seq_01"
    assert results[0]["length"] == 8
    assert results[0]["gc_content"] == 50.0

    assert results[1]["id"] == "seq_02"
    assert results[1]["length"] == 4
    assert results[1]["gc_content"] == 100.0


def test_analyze_fasta_preserves_sequence_information(tmp_path):
    fasta_file = tmp_path / "sequence.fasta"

    fasta_file.write_text(
        ">seq_01 Human gene\n"
        "ATGC\n"
    )

    results = analyze_fasta(fasta_file)

    assert results[0]["description"] == "seq_01 Human gene"
    assert results[0]["sequence"] == "ATGC"
    assert results[0]["nucleotide_counts"]["A"] == 1

