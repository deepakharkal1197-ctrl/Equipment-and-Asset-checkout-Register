from database import create_tables

from services import (
    register_asset,
    view_assets,
    checkout_asset,
    return_asset,
    update_maintenance
)

print("THIS IS THE CORRECT MAIN FILE")
def main():

    create_tables()

    while True:

        print("\n==========================================")
        print("   EQUIPMENT AND ASSET CHECKOUT REGISTER")
        print("==========================================")

        print("1. Register New Asset")
        print("2. View All Assets")
        print("3. Checkout Asset")
        print("4. Return Asset")
        print("5. Update Maintenance Status")
        print("6. Exit")

        print("==========================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            register_asset()
        elif choice == "2":
         print("Option 2 selected")
         view_assets()
         print("Function completed")


        elif choice == "3":
            checkout_asset()

        elif choice == "4":
            return_asset()

        elif choice == "5":
            update_maintenance()

        elif choice == "6":
            print("Thank you for using our system!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()