import pytest


from dna_analyzer.fasta import parse_fasta


def test_parse_single_sequence(tmp_path):
    fasta_file = tmp_path / "single.fasta"
    fasta_file.write_text(
        ">seq_01 Human gene\n"
        "ATGC\n"
        "GCTA\n"
    )

    result = parse_fasta(fasta_file)

    assert result == [
        {
            "id": "seq_01",
            "description": "seq_01 Human gene",
            "sequence": "ATGCGCTA"
        }
    ]


def test_parse_multiple_sequences(tmp_path):
    fasta_file = tmp_path / "multiple.fasta"
    fasta_file.write_text(
        ">seq_01 Human gene\n"
        "ATGC\n"
        ">seq_02 Mouse gene\n"
        "GGCC\n"
    )

    result = parse_fasta(fasta_file)

    assert len(result) == 2
    assert result[0]["sequence"] == "ATGC"
    assert result[1]["sequence"] == "GGCC"

def test_parse_invalid_dna(tmp_path):
    fasta_file = tmp_path / "invalid.fasta"
    fasta_file.write_text(
        ">seq_01\n"
        "ATGX\n"
    )

    with pytest.raises(ValueError):
        parse_fasta(fasta_file)

def test_parse_empty_sequence(tmp_path):
    fasta_file = tmp_path / "empty_sequence.fasta"
    fasta_file.write_text(
        ">seq_01\n"
    )

    with pytest.raises(ValueError):
        parse_fasta(fasta_file)


def test_parse_lowercase_sequence(tmp_path):
    fasta_file = tmp_path / "lowercase.fasta"
    fasta_file.write_text(
        ">seq_01\n"
        "atgc\n"
    )

    result = parse_fasta(fasta_file)

    assert result[0]["sequence"] == "ATGC"


def test_parse_empty_file(tmp_path):
    fasta_file = tmp_path / "empty.fasta"
    fasta_file.write_text("")

    with pytest.raises(ValueError):
        parse_fasta(fasta_file)