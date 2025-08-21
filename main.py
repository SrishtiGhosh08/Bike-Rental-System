class BikeRentalSystem:
    def __init__(self, stock=10):
        self.stock = stock
        self.rented = 0

    def display_bikes(self):
        print(f"Available bikes: {self.stock}")
        print(f"Rented bikes  : {self.rented}")

    def rent_bike(self, n):
        if n <= 0:
            print("Invalid number of bikes.")
        elif n > self.stock:
            print("Sorry, not enough bikes available.")
        else:
            self.stock -= n
            self.rented += n
            print(f"You have rented {n} bike(s).")

    def return_bike(self, n):
        if n <= 0 or n > self.rented:
            print("Invalid return count.")
        else:
            self.stock += n
            self.rented -= n
            print(f"You have returned {n} bike(s).")


def main():
    system = BikeRentalSystem(stock=200)  # start with 5 bikes

    while True:
        print("\n===== Bike Rental System =====")
        print("1. Display available bikes")
        print("2. Rent a bike")
        print("3. Return a bike")
        print("4. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 1:
            system.display_bikes()
        elif choice == 2:
            try:
                n = int(input("How many bikes do you want to rent? "))
                system.rent_bike(n)
            except ValueError:
                print("Invalid input.")
        elif choice == 3:
            try:
                n = int(input("How many bikes do you want to return? "))
                system.return_bike(n)
            except ValueError:
                print("Invalid input.")
        elif choice == 4:
            print("Thank you for using the Bike Rental System.")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
