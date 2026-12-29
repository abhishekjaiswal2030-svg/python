#tolltax check
with open("blacklist.txt") as f:
    blacklist = set(line.strip())
class Vehicle:
    def __init__(self,owner_name,number,vehicle_type):
        self.owner_name=owner_name
        self.number=number 
        self.vehicle_type=vehicle_type
    def get_toll(self):
        pass
print(blacklist[0])
