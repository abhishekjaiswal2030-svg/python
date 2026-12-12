class vehicle:
    def __init__(self,brand,speed,c_name):
        self.brand=brand
        self.speed=speed
        self.c_name=c_name
    def vehicle_display(self):
        print('Brand:',self.brand)
        print('Speed:',self.speed)
        print('name:',self.c_name)
class car(vehicle):
        def __init__(self, brand, speed,mileage):
            self.mileage=mileage
            super().__init__(brand, speed,"BMW")
        def vehicle_display(self):
             super().vehicle_display()
             print('Mileage:',self.mileage,self.speed)

user=car("bmw",150,17)
print(user.brand)
print(user.speed)
user.vehicle_display()