class Engine:
    def __init__(self, cc):
        self.cc = cc

class Wheel:
    def __init__(self, size):
        self.size = size

class Car:
    def __init__(self, name, model, cc, size):
        self.name = name
        self.model = model
        self.engine = Engine(cc)
        self.wheel = Wheel(size)

    def display(self):
        print("Name:", self.name)
        print("Model:", self.model)
        print("Engine CC:", self.engine.cc)
        print("Wheel Size:", self.wheel.size)

# Create a Car object and display details
car1 = Car("Maruthi", 2025, 800, 24)
car1.display()
