'''
Q4. Inheritance – Vehicle Management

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
class vehicle():
    def __init__(self,brand,speed):
        self.brand=brand
        self.speed=speed
    def vehicle_display(self):
        print('Brand:',self.brand)
        print('Speed:',self.speed)
    class car():
        def __init__(self,fuel_type):
            self.fuel_type=fuel_type
        def car_display(self):
            print('Fuel type:',self.fuel_type)
    class bike():
        def __init__(self,mileage):
            self.mileage=mileage
        def bike_display(self):
            print('Mileage:',self.mileage)

user=vehicle('BMW',300)
user_1=car("Petrol")
user.vehicle_display()
