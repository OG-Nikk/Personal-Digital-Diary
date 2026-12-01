# PERSONAL DIGITAL DIARY
# The entries are saved in the folder where you run this program.
FILE_NAME = "diary_entries.txt"

def load_entries():
    """Read saved entries from the file."""
    entries = []
    try:
        file = open(FILE_NAME, "r")
        for line in file:
            parts = line.strip().split("|", 2)
            if len(parts) == 3:
                entries.append(parts)
        file.close()
    except FileNotFoundError:
        pass  # No file yet: start with an empty diary.
    return entries


def save_entries(entries):
    """Save entries. Each line contains date, title, and text."""
    file = open(FILE_NAME, "w")
    for entry in entries:
        file.write("|".join(entry) + "\n")
    file.close()


def show_entry(number, entry):
    """Display one entry."""
    print("\nEntry", number)
    print("Date and time:", entry[0])
    print("Title:", entry[1])
    print("Text:", entry[2])


# Load the diary when the program starts.
entries = load_entries()

print("PERSONAL DIGITAL DIARY")
print("Create an application where users can write, view, search and manage daily journal entries with dates.")

while True:
    print("\n1. Write an entry")
    print("2. View all entries")
    print("3. Search by date")
    print("4. Search by word")
    print("5. Edit an entry")
    print("6. Delete an entry")
    print("7. Exit")

    choice = input("Choose 1-7: ")

    if choice == "1":
        date = input("Date and time (example: 2026-11-26 14:30): ")
        title = input("Title: ").replace("|", "/")
        text = input("Write your entry on one line: ").replace("|", "/")
        entries.append([date, title, text])
        save_entries(entries)
        print("Entry saved.")

    elif choice == "2":
        if len(entries) == 0:
            print("No entries yet.")
        else:
            for i in range(len(entries)):
                show_entry(i + 1, entries[i])

    elif choice == "3":
        date = input("Date to find (example: 2026-11-26): ")
        found = False
        for i in range(len(entries)):
            if entries[i][0].startswith(date):
                show_entry(i + 1, entries[i])
                found = True
        if not found:
            print("No entries found.")

    elif choice == "4":
        word = input("Word to find: ").lower()
        found = False
        for i in range(len(entries)):
            if word in entries[i][1].lower() or word in entries[i][2].lower():
                show_entry(i + 1, entries[i])
                found = True
        if not found:
            print("No entries found.")

    elif choice == "5":
        for i in range(len(entries)):
            show_entry(i + 1, entries[i])
        number = input("Number of the entry to edit: ")
        if number.isdigit() and 1 <= int(number) <= len(entries):
            position = int(number) - 1
            entries[position][1] = input("New title: ").replace("|", "/")
            entries[position][2] = input("New text: ").replace("|", "/")
            save_entries(entries)
            print("Entry updated.")
        else:
            print("That entry number does not exist.")

    elif choice == "6":
        for i in range(len(entries)):
            show_entry(i + 1, entries[i])
        number = input("Number of the entry to delete: ")
        if number.isdigit() and 1 <= int(number) <= len(entries):
            entries.pop(int(number) - 1)
            save_entries(entries)
            print("Entry deleted.")
        else:
            print("That entry number does not exist.")

    elif choice == "7":
        print("Goodbye!")
        break

    else:
        print("Please choose a number from 1 to 7.")
