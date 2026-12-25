import gradebook

PATH = "grades.json"


def main():
    try:
        book = gradebook.load(PATH)
    except gradebook.GradebookError as error:
        print(error)
        return
    while True:
        choice = input("\n1) Add mark  2) Ranking  q) Quit: ").strip()
        if choice == "1":
            name = input("Student: ")
            try:
                mark = int(input("Mark (0-100): "))
                name = gradebook.add_mark(book, name, mark)
            except ValueError:
                print("Mark must be a whole number.")
            except gradebook.GradebookError as error:
                print(error)
            else:
                gradebook.save(PATH, book)
                print(f"Saved for {name}.")
        elif choice == "2":
            if not book:
                print("No marks yet.")
            for place, (name, avg) in enumerate(gradebook.ranking(book), start=1):
                print(f"{place}. {name}: {avg:.2f}")
        elif choice == "q":
            break
        else:
            print("Pick 1, 2 or q.")


if __name__ == "__main__":
    main()
