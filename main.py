from tracker import add_application
def main():
    records = []
    while True:
        print('''Menu:
        1. Add Application 
        2. List Applications 
        3. Exit''')

        choice = input("Enter the option for desired operation: ").strip()

        if choice == "1":
            try:
                company = input("Enter the company's name: ").strip()
                role = input("Enter the role applied for: ").strip()
                status = input("Enter the application status: ").strip()

                add_application(records, company, role, status)
                print("Application recorded")
            except ValueError as e:
                print(e)

        elif choice == "2":
            if records:
                print("The records entered are: ")
                for record in records:
                    print(f"Company name : {record['company']}, Role : {record['role']}, Status : {record['status']}")
            else:
                print("No applications yet.")
            
        elif choice == "3":
            print("Exit")
            break

        else:
            print("Invalid option! Choose from 1-3.")

if __name__ == "__main__":
    main()