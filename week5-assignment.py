# ACTIVITY ONE

# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"Device: {self.brand} {self.model}"

# Child class (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # call parent constructor
        self.storage = storage
        self.battery = battery

    def make_call(self, number):
        return f"call Calling {number} from {self.brand} {self.model}"

    def check_battery(self):
        return f"battery Battery level: {self.battery}%"

    def install_app(self, app_name):
        return f"install Installing {app_name}..."

# Create objects
phone1 = Smartphone("Apple", "iPhone 14", "128GB", 85)
phone2 = Smartphone("Samsung", "Galaxy S22", "256GB", 60)

# Test methods
print(phone1.device_info())
print(phone1.make_call("123-456-7890"))
print(phone1.check_battery())
print(phone2.install_app("WhatsApp"))





# ACTIVITY TWO

class Vehicle:
    def move(self):
        pass  

class Car(Vehicle):
    def move(self):
        return "Car Driving on the road"

class Plane(Vehicle):
    def move(self):
        return "Plane Flying in the sky"

class Boat(Vehicle):
    def move(self):
        return "Ship Sailing on water"

# Create a list of vehicles
vehicles = [Car(), Plane(), Boat()]

# Demonstrate polymorphism
for v in vehicles:
    print(v.move())



