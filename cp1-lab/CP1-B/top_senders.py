import sys


# --- MACHINE 1: Does the counting and sorting ---
def get_top_senders(filename, limit=5):
    counts = {}  # Exact same dictionary you already know!

    # 'with' opens the file and automatically closes it when finished
    with open(filename, "r") as fhand:
        for line in fhand:
            if not line.startswith("From "):
                continue
            words = line.split()
            if len(words) >= 2:  # Safety check so empty "From " lines don't crash
                email = words[1]
                counts[email] = counts.get(email, 0) + 1

    # Sorts the dictionary from biggest count to smallest, and grabs the top 'limit'
    sorted_list = sorted(counts.items(), key=lambda item: item[1], reverse=True)
    return sorted_list[:limit]  # Hands back the final top 5 list


# --- MACHINE 2: Controls the program ---
def main():
    # Checks if you typed a filename in the terminal; otherwise uses mbox-short.txt
    if len(sys.argv) > 1:
        filename = sys.argv[1]
    else:
        filename = "mbox-short.txt"

    # Calls Machine 1, catches the returned list, and prints it
    top_people = get_top_senders(filename, 5)
    for sender, count in top_people:
        print(sender, count)


# --- THE START BUTTON ---
if __name__ == "__main__":
    main()

# For Test
# python3 ~/cp1-lab/top_senders.py ~/cp1-lab/mbox-short.txt
