import database as db
 
class Admin:
    def __init__(self):
        self.data = db.load_data()
 
    def view_all_meters(self):
        if not self.data:
            print("No meters found.")
            return
        for meter_id in self.data:
            print(f"\nMeter ID   : {meter_id}")
            print(f"Owner      : {self.data[meter_id]['owner_name']}")
            print(f"Balance    : {self.data[meter_id]['balance']}")
            print(f"Alarm      : {self.data[meter_id]['alarm_status']}")
            print(f"Blocked    : {self.data[meter_id]['is_blocked']}")
 
    def block_meter(self):
        self.data = db.load_data()
        meter_id = input("Enter meter ID to block: ")
        db.block_meter(self.data, meter_id)
 
    def add_meter(self):
        self.data = db.load_data()
        meter_id = input("Enter meter ID: ")
        owner_name = input("Enter owner name: ")
        db.add_meter(self.data, owner_name, meter_id)
        print(f"Meter {meter_id} added successfully!")
