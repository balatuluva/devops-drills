from collections import Counter


def top_sender_sorted(lines: list[str]) -> tuple[str, int]:
    """
    Exercise 1: Count 'From ' lines, sort by count descending using tuples,
    and return the top sender as (email, count).
    """
    counts: dict[str, int] = {}

    for line in lines:
        if line.startswith("From "):
            words = line.split()
            if len(words) > 1:
                email = words[1]
                counts[email] = counts.get(email, 0) + 1

    if not counts:
        return ("", 0)

    # Create a list of (count, email) tuples and sort descending
    ranked = sorted([(count, email) for email, count in counts.items()], reverse=True)
    top_count, top_email = ranked[0]

    return (top_email, top_count)


def hour_counts(lines: list[str]) -> list[tuple[str, int]]:
    """
    Exercise 2: Extract the hour from 'From ' lines (e.g., '09' from '09:14:16')
    and return a list of (hour, count) tuples sorted by hour ascending.
    """
    counts: dict[str, int] = {}

    for line in lines:
        if line.startswith("From "):
            words = line.split()
            # Standard mbox format: From stephen.marquard@uct.ac.za Sat Jan  5 09:14:16 2008
            if len(words) > 5 and ":" in words[5]:
                hour = words[5].split(":")[0]
                counts[hour] = counts.get(hour, 0) + 1

    return sorted(counts.items())


def letter_frequencies(text: str) -> list[tuple[float, str]]:
    """
    Exercise 3: Calculate relative letter frequencies (0.0 to 1.0),
    ignoring case and non-letters, sorted from highest frequency to lowest.
    """
    letters = [char.lower() for char in text if char.isalpha()]
    total_letters = len(letters)

    if total_letters == 0:
        return []

    counts = Counter(letters)

    # Create (frequency, letter) tuples
    frequencies = [
        (count / total_letters, letter) for letter, count in counts.items()
    ]

    # Sort by frequency descending, then alphabetically ascending for deterministic ties
    frequencies.sort(key=lambda item: (-item[0], item[1]))

    return frequencies
