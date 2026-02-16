class Vehicle:
    def __init__(self,name,mileage,max_speed):
        self.name=name
        self.mileage=mileage
        self.max_speed=max_speed 
class Bus(Vehicle):
    pass
b1=Bus("Volvo",100,12)
print(f"The name is {b1.name}")
print(f"The mileage is {b1.mileage}")
print(f"The speed is {b1.max_speed}")

        