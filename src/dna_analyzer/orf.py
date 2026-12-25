def find_orfs(sequence: str, strand: str = "+") -> list[dict]:
    if strand not in {"+", "-"}:
        raise ValueError("strand must be '+' or '-'")

    sequence = sequence.upper()
    stop_codons = {"TAA", "TAG", "TGA"}
    orfs = []

    for start in range(len(sequence) - 2):
        if sequence[start:start + 3] != "ATG":
            continue

        for pos in range(start + 3, len(sequence) - 2, 3):
            codon = sequence[pos:pos + 3]

            if codon in stop_codons:
                end = pos + 3

                orfs.append({
                    "start": start,
                    "end": end,
                    "sequence": sequence[start:end],
                    "strand": strand,
                })

                break

    return orfs


def reverse_complement(sequence: str) -> str:
    sequence = sequence.upper()

    complement = str.maketrans({
        "A": "T",
        "T": "A",
        "C": "G",
        "G": "C",
    })

    return sequence.translate(complement)[::-1]


def find_orfs_both_strands(sequence: str) -> list[dict]:
    sequence = sequence.upper()
    sequence_length = len(sequence)

    # Cari ORF pada forward strand
    forward_orfs = find_orfs(sequence, strand="+")

    # Buat reverse complement
    reverse_sequence = reverse_complement(sequence)

    # Cari ORF pada reverse strand
    reverse_orfs = find_orfs(reverse_sequence, strand="-")

    # Konversi koordinat reverse ke DNA asli
    for orf in reverse_orfs:
        old_start = orf["start"]
        old_end = orf["end"]

        orf["start"] = sequence_length - old_end
        orf["end"] = sequence_length - old_start

    return forward_orfs + reverse_orfs
