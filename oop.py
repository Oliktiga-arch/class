# Base class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
    
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number} 📞")
    
    def info(self):
        print(f"Smartphone: {self.brand} {self.model}, Storage: {self.storage}GB")

# Subclass (Inheritance + Encapsulation)
class iPhone(Smartphone):
    def __init__(self, model, storage, face_id=True):
        super().__init__("Apple", model, storage)
        self.__face_id = face_id   # private attribute (encapsulation)

    def unlock(self):
        if self.__face_id:
            print(f"{self.model} unlocked using Face ID 🔓")
        else:
            print(f"{self.model} unlocked using passcode 🔑")

# Example usage
phone1 = Smartphone("Samsung", "Galaxy S22", 128)
phone2 = iPhone("iPhone 14 Pro", 256)

phone1.info()
phone1.call("123-456-7890")

phone2.info()
phone2.unlock()
class Vehicle:
    def move(self):
        pass

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")

# Example usage
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()   # Polymorphism at work! 🎭




