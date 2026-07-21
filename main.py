from user import User
from admin import Admin
import database as db

while True:
    print("\n=== Prepaid Meter System ===")
    print("1. User Login")
    print("2. Admin Login")
    print("3. Exit")
    choice = input("Select: ")

    if choice == "1":
        meter_id = input("Enter meter ID: ")
        data = db.load_data()
        meter = db.search_meter(meter_id, data)

        if meter is None:
            print("Meter not found! Contact admin.")
        elif meter["is_blocked"]:
            print("Your meter is blocked! Please recharge and contact admin.")
        else:
            user = User(meter_id, meter["owner_name"], meter["alarm_status"], meter["balance"])

            while True:
                print("\n=== User Menu ===")
                print("1. Recharge")
                print("2. Balance Check")
                print("3. Consume Units")
                print("4. Alarm Control")
                print("5. Back")
                u_choice = input("Select: ")

                if u_choice == "1":
                    user.recharge()
                    # save updated balance to database
                    data = db.load_data()
                    data[meter_id]["balance"] = user.balance
                    data[meter_id]["alarm_status"] = user.alarm_status
                    db.save_data(data)
                elif u_choice == "2":
                    user.balance_check()
                elif u_choice == "3":
                    user.consume_units()
                    # save updated balance to database
                    data = db.load_data()
                    data[meter_id]["balance"] = user.balance
                    data[meter_id]["alarm_status"] = user.alarm_status
                    db.save_data(data)
                elif u_choice == "4":
                    user.alarm_control()
                elif u_choice == "5":
                    break

    elif choice == "2":
        admin = Admin()

        while True:
            print("\n=== Admin Menu ===")
            print("1. View All Meters")
            print("2. Block Meter")
            print("3. Add Meter")
            print("4. Back")
            a_choice = input("Select: ")

            if a_choice == "1":
                admin.view_all_meters()
            elif a_choice == "2":
                admin.block_meter()
            elif a_choice == "3":
                admin.add_meter()
            elif a_choice == "4":
                break

    elif choice == "3":
        print("Goodbye!")
        break