import json

def load_data():
    try:
        with open("data.json","r") as f:
            data=json.load(f)
    except FileNotFoundError:
        data={}
        print("Doesn't exist")
    
    return data
def save_data(data): 
    with open("data.json","w") as f:
        json.dump(data,f,indent=4)
def search_meter(meter_id,data):
        if meter_id in data:
            print("Meter found")
            return data[meter_id]
        else:
            print("Meter doesn't exist")
def add_meter(data,owner_name,meter_id):
    data[meter_id]={
        "owner_name":owner_name,
        "balance":0,
        "alarm_status":False,
        "is_blocked":False
        }
    save_data(data)
    
def block_meter(data,meter_id):
    if meter_id in data:
        
        data[meter_id]["is_blocked"]=True
        save_data(data)
    else:
        print("Meter not exist")
   
     
   

