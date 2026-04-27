class Vehicle:
    
    def __init__(vehicleType):
        print("Vehicle is a ", vehicleType)

class Car(Vehicle):
    def __init__(self):
        Vehicle.__init__("Car")

print(issubclass(Car,Vehicle))