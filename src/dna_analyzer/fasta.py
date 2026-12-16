from dna_analyzer.sequence import validate_dna

def _make_record(header: str, sequence: list[str]) -> dict:
    """
    Convert a FASTA header and sequence lines into a record.
    """
    header_parts = header[1:].split(maxsplit=1)

    if not header_parts:
        raise ValueError("FASTA header must contain an identifier")

    sequence_id = header_parts[0]
    description = header[1:]

    sequence_string = "".join(sequence).upper()

    if not sequence_string:
        raise ValueError("FASTA sequence cannot be empty")

    if not validate_dna(sequence_string):
        raise ValueError(f"Invalid DNA Sequence in record: {sequence_id}")

    return {
        "id": sequence_id,
        "description": description,
        "sequence": sequence_string,
    }


def parse_fasta(file_path: str) -> list[dict]:
    """
    Parse a FASTA file and return a list of sequence records.
    """
    records = []
    current_header = None
    current_sequence = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):
                if current_header is not None:
                    records.append(
                        _make_record(current_header, current_sequence)
                    )

                current_header = line
                current_sequence = []

            else:
                if current_header is None:
                    raise ValueError("Sequence found before FASTA header")

                current_sequence.append(line)

    if current_header is not None:
        records.append(
            _make_record(current_header, current_sequence)
        )

    if not records:
        raise ValueError("FASTA file contains no sequences")

    return records