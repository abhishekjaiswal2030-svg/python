'''
Q4. Inheritance Vehicle Management

3 classes banao:
- Vehicle (Parent class)
- Car (Child class)
- Bike (Child class)
Requirements:
- Vehicle mein brand aur speed rakho.
- Car mein fuel_type add karo.
- Bike mein mileage add karo.
- Har class ka apna display() method hona chahiye.

'''
class vehicle:
    def __init__(self,brand,speed):
        self.brand=brand
        self.speed=speed
    def vehicle_display(self):
        print('Brand:',self.brand)
        print('Speed:',self.speed)
class car(vehicle):
        def __init__(self,brand, speed,fuel_type):
             super().__init__(brand, speed)
             self.fuel_type=fuel_type
        def car_display(self):
            super().vehicle_display()
            print('Fuel type:',self.fuel_type)
class bike(vehicle):
        def __init__(self, brand, speed,mileage):
             super().__init__(brand, speed)
             self.mileage=mileage
        def bike_display(self):
            super().vehicle_display()
            print('Mileage:',self.mileage)

user=vehicle('BMW',300)
user_1=car('BMW',500,"Petrol")
user_2=bike("BMW",150,5)
user.vehicle_display()
user_1.car_display()
user_2.bike_display()