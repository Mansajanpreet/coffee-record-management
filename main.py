import add_coffee_record
import search_coffee_records
import modify_coffee_records
import delete_coffee_record


def main():
    while True:
        print("\nCOFFEE RECORD MANAGEMENT SYSTEM")
        print("1. Add coffee record")
        print("2. Search coffee record")
        print("3. Modify coffee record")
        print("4. Delete coffee record")
        print("5. Exit")
        choice = input("Enter your choice: ")
        try:
            if choice == "1":
                add_coffee_record.main()
            elif choice == "2":
                search_coffee_records.main()
            elif choice == "3":
                modify_coffee_records.main()
            elif choice == "4":
                delete_coffee_record.main()
            elif choice == "5":
                break
            else:
                print("Please choose 1–5.")
        except FileNotFoundError:
            print("No inventory file found. Add a record first.")
        except ValueError:
            print("Invalid number or record data.")


if __name__ == "__main__":
    main()
