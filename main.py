from GradeBook import GradeBook

gradebook = GradeBook()

def main():
    print("************* Student GradeBook *************")

    isRunning = True

    while isRunning:
        print("\n1. Add Student")
        print("2. Get Student average")
        print("3. Get Total Average")
        print("4. Display All")
        print("5. Exit\n")

        choice = int(input("Enter your choice: "))
        match choice:
            case 1:
                gradebook.add_student()
            case 2:
                gradebook.get_saverage()
            case 3:
                print(f"Class Mean: {gradebook.get_average()}")
            case 4:
                gradebook.display_all()
            case 5:
                isRunning = False
            case _:
                print("Invalid choice!!")

if __name__ == "__main__":
    main()