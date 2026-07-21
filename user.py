import random
import string
from database import*
UNITS_PER_HOUR = 40
RATE_PER_UNIT = 12
class User:
    def __init__(self,meter_id,owner_name,alarm_status=False,balance=0):
        self.meter_id=meter_id
        self.owner_name=owner_name
        self.alarm_status=alarm_status
        self.balance=balance
        
    def  recharge(self):
        mobile_banking=input("Select mobile banking(Bkash/Nagad):").lower()
        if mobile_banking in ["bkash","nagad"]:
            Id=int(input("Enter your meter id:"))
            Amount=int(input("Enter amount: "))
            token_no="".join(random.choices(string.digits,k=20))
            s_token="-".join(token_no[i:i+4] for i in range(0,len(token_no),4))
            print(f"Your DPDC token is: {s_token}")
            token=input("Enter token no:")
            if s_token==token:
                self.balance+=Amount
                print("Recharge successfull")
                self.alarm_status=False
            else:
                print("Invalid token!! Try again")
        else:
            print("Invalid Input!Enter Bkash or Nagad")
    def balance_check(self):   
        print(self.balance)
    def consume_units(self):
        self.balance-=(UNITS_PER_HOUR *RATE_PER_UNIT )
        if self.balance<=0:
            data=load_data()
            meter=search_meter(self.meter_id,data)
            if meter:
                
                data[self.meter_id]["is_blocked"] = True
                save_data(data) 
                print("Meter is blocked")
                self.alarm_status=True
        
        elif self.balance<=100:
            self.alarm_status=True
            print("Balance is low")
            req=input("Do you want to recharge?(yes/no):").lower()
            if req=="yes":
                return self.recharge()
            else:
                print("Recharge soon or your meter will be blocked")
        else:
            self.alarm_status=False
    def alarm_control(self):
        self.consume_units()
        if self.alarm_status==True:
            print("Press enter to turn off alarm")
            press=input()
            if press=="":
                self.alarm_status=False
            
        


