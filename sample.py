train_details = [
            {"train_no": 123, "train_name": "A", "seats": 50, "status": 1},
            {"train_no": 124, "train_name": "B", "seats": 50, "status": 0},
            {"train_no": 125, "train_name": "C", "seats": 50, "status": 1},
            {"train_no": 126, "train_name": "D", "seats": 50, "status": 1},
            {"train_no": 127, "train_name": "E", "seats": 50, "status": 0}
]


class Train:
    def __init__(self, train_details):
        self.train_details = train_details

    def view_train(self):
        found = False
        for train in self.train_details:
            if train["status"] == 1:
                found = True
                print(f"Train number: {train['train_no']} , Train name: {train['train_name']} , Available seats: {train['seats']}")
        if not found:
            print("No active trains available.")

    def book_ticket(self):
        try:
            train_num = int(input("Enter your train number: "))
            num_seats = int(input("Enter how many seats you need: "))
            user_name = input("Enter your name: ")
            booked = False

            for train in self.train_details:
                if train["train_no"] == train_num:
                    if train["status"] == 1 and train["seats"] >= num_seats:
                        train["seats"] -= num_seats
                        print(f"Name: {user_name}, you have booked {num_seats} seat(s). Remaining seats: {train['seats']}")
                        booked = True
                    else:
                        print("Train is not active or not enough seats.")
                    break 
            if not booked:
                print("Invalid train number or booking failed.")
        except Exception as e:
            print("Error during booking:", e)

    def cancel_ticket(self):
        try:
            train_num = int(input("Enter your train number: "))
            num_seats = int(input("Enter how many seats to cancel?: "))
            user_name = input("Enter your name: ")
            cancelled = False

            for train in self.train_details:
                if train["train_no"] == train_num:
                    if train["status"] == 1 and train["seats"] + num_seats <= 50:
                        train["seats"] += num_seats
                        print(f"Name: {user_name}, you cancelled {num_seats} seat(s). Updated seats: {train['seats']}")
                        cancelled = True
                    else:
                        print("Invalid cancellation: too many seats or inactive train.")
                    break
            if not cancelled:
                print("Train not found or cancellation failed.")
        except Exception as e:
            print("Error during cancellation:", e)
        


train = Train(train_details)


while True:
    
    print("\nMenu:")
    print("1. View available trains")
    print("2. Book train ticket")
    print("3. Cancel your ticket")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        train.view_train()
    elif choice == "2":
        train.book_ticket()
    elif choice == "3":
        train.cancel_ticket()
    elif choice == "4":
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please enter 1-4.")

    
