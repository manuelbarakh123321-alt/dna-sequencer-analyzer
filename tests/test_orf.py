from dna_analyzer.orf import find_orfs


def test_find_orfs_complete():
    result = find_orfs("ATGAAATAA")

    assert result == [
        {
            "start": 0,
            "end": 9,
            "sequence": "ATGAAATAA",
        }
    ]

def test_find_orfs_without_stop():
    assert find_orfs("ATGAAA") == []


def test_find_orfs_two_complete_orfs():
    assert find_orfs("ATGAAATAAATGCCCTAG") == [
        {"start": 0, "end": 9, "sequence": "ATGAAATAA"},
        {"start": 9, "end": 18, "sequence": "ATGCCCTAG"},
    ]