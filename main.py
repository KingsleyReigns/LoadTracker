from datetime import datetime
from db import check_broker, add_broker, add_load, view_loads, get_load_id, add_expense

print("--- Welcome to Load tracker ---")
print()

while True:
    print("1. Check broker")
    print("2. Add broker")
    print("3. Add load")
    print("4. View past loads")
    print("5. Add expense")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice (1-6): "))
    except ValueError:
        print("Invalid input. Please enter a number between 1 and 6.")
        continue
    except (EOFError, KeyboardInterrupt):
        print("\nExiting the program. Goodbye!")
        break

    if choice == 1:
        mc_number = input("Enter Broker's MC number: ").strip()
        if not mc_number.isdigit():
            print("Invalid MC number. Please enter a valid number.")
            continue
        broker = check_broker(mc_number)

        if broker is None:
            print(f"No broker found with MC number {mc_number}.")
        else:
            broker_id, broker_name, mc_number, status = broker
            print(f"Broker Name: {broker_name}")
            print(f"MC Number: {mc_number}")
            print(f"Status: {status}")

    elif choice == 2:
        broker_name = input("Enter Broker's Name: ").strip()
        mc_number = input("Enter Broker's MC number: ").strip()
        if not mc_number.isdigit():
            print("Invalid MC number. Please enter a valid number.")
            continue
        broker_phone = input("Enter Broker's Phone Number: ").strip()
        broker_email = input("Enter Broker's Email Address: ").strip()
        status = input(
            "Enter Broker's Status (Approved | Not Approved | Do not use): "
        ).strip().lower()
        if status not in ["approved", "not approved", "do not use"]:
            print("Invalid status. Please enter one of the following: Approved, Not Approved, Do not use.")
            continue

        add_broker(broker_name, mc_number, broker_phone, broker_email, status)
        print(f"Broker {broker_name} added successfully.")

    elif choice == 3:
        # --- Broker (optional) ---
        mc_number = input("Broker's MC number (press Enter to skip): ").strip()
        broker_id = None
        if mc_number != "":
            if not mc_number.isdigit():
                print("Invalid MC number. Please enter numbers only.")
                continue
            broker = check_broker(mc_number)
            if broker is None:
                print("Broker not in system. Saving load without a broker.")
            else:
                broker_id = broker[0]

        # --- Numbers from the BOL ---
        load_number = input("Load number (BOL): ").strip()
        pickup_number = input("Pickup number: ").strip()
        try:
            rate = float(input("Rate: "))
        except ValueError:
            print("Invalid rate. Please enter a number.")
            continue

        # --- Shipper and receiver ---
        shipper_name = input("Shipper name: ").strip()
        shipper_address = input("Shipper address: ").strip()
        receiver_name = input("Receiver name: ").strip()
        receiver_address = input("Receiver address: ").strip()

        # --- Route and miles ---
        origin = input("Origin city: ").strip()
        destination = input("Destination city: ").strip()
        try:
            loaded_miles = int(input("Loaded miles: "))
            deadhead_miles = int(input("Deadhead miles (0 if none): "))
            load_weight = float(input("Load weight (lbs): "))
        except ValueError:
            print("Miles must be whole numbers and weight must be a number.")
            continue
        if rate <= 0 or loaded_miles <= 0 or deadhead_miles < 0 or load_weight <= 0:
            print("Rate, loaded miles and weight must be above 0, and deadhead can't be negative.")
            continue

        # --- Load details ---
        load_type = input("Load type (hazmat | non hazmat): ").strip().lower()
        if load_type not in ["hazmat", "non hazmat"]:
            print("Invalid load type.")
            continue
        trailer_type = input(
            "Trailer type (dry van | reefer | flatbed | step deck | "
            "lowboy | conestoga | double drop | tanker): "
        ).strip().lower()
        if trailer_type not in [
            "dry van", "reefer", "flatbed", "step deck",
            "lowboy", "conestoga", "double drop", "tanker",
        ]:
            print("Invalid trailer type.")
            continue

        # --- Dates ---
        try:
            pickup_date = datetime.strptime(
                input("Pickup date (YYYY-MM-DD): ").strip(), "%Y-%m-%d"
            ).date()
            delivery_date = datetime.strptime(
                input("Delivery date (YYYY-MM-DD): ").strip(), "%Y-%m-%d"
            ).date()
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD, like 2026-12-30.")
            continue

        # --- Pickup window ---
        print("Pickup: 1. FCFS  2. By appointment")
        pickup_choice = input("Choose 1 or 2: ").strip()
        pickup_time = None
        if pickup_choice == "1":
            pickup_type = "fcfs"
        elif pickup_choice == "2":
            pickup_type = "by appointment"
            try:
                pickup_time = datetime.strptime(
                    input("Appointment time (HH:MM, 24-hour): ").strip(), "%H:%M"
                ).time()
            except ValueError:
                print("Invalid time. Use HH:MM, like 14:30.")
                continue
        else:
            print("Invalid choice.")
            continue

        # --- Delivery window ---
        print("Delivery: 1. FCFS  2. Straight through  3. By appointment")
        delivery_choice = input("Choose 1, 2 or 3: ").strip()
        delivery_time = None
        if delivery_choice == "1":
            delivery_type = "fcfs"
        elif delivery_choice == "2":
            delivery_type = "straight through"
        elif delivery_choice == "3":
            delivery_type = "by appointment"
            try:
                delivery_time = datetime.strptime(
                    input("Appointment time (HH:MM, 24-hour): ").strip(), "%H:%M"
                ).time()
            except ValueError:
                print("Invalid time. Use HH:MM, like 14:30.")
                continue
        else:
            print("Invalid choice.")
            continue

        add_load(
            broker_id, load_number, rate, pickup_number,
            shipper_name, shipper_address, receiver_name, receiver_address,
            origin, destination, deadhead_miles, loaded_miles,
            load_type, trailer_type, load_weight,
            pickup_date, delivery_date,
            pickup_type, delivery_type, pickup_time, delivery_time,
        )
        print(f"Load {load_number} added successfully.")

    elif choice == 4:
        loads = view_loads()
        if not loads:
            print("No loads yet.")
        else:
            print()
            print(f"{'Load #':<12} | {'Date':<10} | {'Route':<20} | {'Rate':>10} | {'Broker':<22} | {'MC':<8}")
            print("-" * 103)
            for load_number, pickup_date, origin, destination, rate, broker, mc in loads:
                route = f"{origin} to {destination}"
                money = "$" + format(rate, ",.2f")
                print(f"{load_number:<12} | {str(pickup_date):<10} | {route:<20} | {money:>10} | {broker:<22} | {mc:<8}")
            print()

    elif choice == 5:
        load_number = input("Load number (BOL) for this expense: ").strip()
        load_id = get_load_id(load_number)
        if load_id is None:
            print("Load not found. Add the load first (choice 3).")
            continue

        expense_type = input(
            "Expense type (fuel | toll | permits | lodge | repair): "
        ).strip().lower()
        if expense_type not in ["fuel", "toll", "permits", "lodge", "repair"]:
            print("Invalid expense type.")
            continue

        try:
            expense_amount = float(input("Amount: "))
        except ValueError:
            print("Invalid amount. Please enter a number.")
            continue
        if expense_amount <= 0:
            print("Amount must be above 0.")
            continue

        try:
            expense_date = datetime.strptime(
                input("Expense date (YYYY-MM-DD): ").strip(), "%Y-%m-%d"
            ).date()
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD, like 2026-12-30.")
            continue

        expense_notes = input("Notes (press Enter to skip): ").strip()
        if expense_notes == "":
            expense_notes = None

        add_expense(load_id, expense_type, expense_amount, expense_date, expense_notes)
        print("Expense added successfully.")


    elif choice == 6:
        print("Exiting the program. Goodbye!")
        break
    else:
        print("Not ready yet")