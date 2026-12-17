def find_orfs(sequence: str) -> list[dict]:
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
                })

                break

    return orfs