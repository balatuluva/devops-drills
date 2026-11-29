import pytest
from exercises import hour_counts, letter_frequencies, top_sender_sorted

SAMPLE_MBOX = [
    "From stephen.marquard@uct.ac.za Sat Jan  5 09:14:16 2008",
    "From: stephen.marquard@uct.ac.za",
    "From louis@media.berkeley.edu Fri Jan  4 18:10:48 2008",
    "From zqian@umich.edu Fri Jan  4 16:10:39 2008",
    "From louis@media.berkeley.edu Fri Jan  4 16:08:23 2008",
    "From louis@media.berkeley.edu Fri Jan  4 09:05:10 2008",
]


def test_top_sender_sorted_matches_max_loop_result():
    # Compute expected result via a traditional maximum loop
    counts = {}
    for line in SAMPLE_MBOX:
        if line.startswith("From "):
            email = line.split()[1]
            counts[email] = counts.get(email, 0) + 1

    max_email = None
    max_count = None
    for email, count in counts.items():
        if max_count is None or count > max_count:
            max_email = email
            max_count = count

    expected = (max_email, max_count)
    assert top_sender_sorted(SAMPLE_MBOX) == expected
    assert top_sender_sorted(SAMPLE_MBOX) == ("louis@media.berkeley.edu", 3)


def test_hour_counts_sorted_by_hour():
    result = hour_counts(SAMPLE_MBOX)
    expected = [
        ("09", 2),
        ("16", 2),
        ("18", 1),
    ]
    assert result == expected


def test_letter_frequencies_ignores_case_and_non_letters():
    sample_text = "Aaa! B-b? 123 C\n"
    # Valid letters: 'a' (3), 'b' (2), 'c' (1) -> total = 6
    result = letter_frequencies(sample_text)

    assert len(result) == 3
    assert result[0][1] == "a"
    assert result[0][0] == pytest.approx(3 / 6)
    assert result[1][1] == "b"
    assert result[1][0] == pytest.approx(2 / 6)
    assert result[2][1] == "c"
    assert result[2][0] == pytest.approx(1 / 6)
