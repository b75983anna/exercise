class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def display_info(self):
        return f"{self.year} {self.make} {self.model}"
    
    def start_engine(self):
        return f"The engine of the {self.display_info()} is starting."
    
car1 = Car("Toyota", "Camry", 2020)
print(car1.start_engine())
    


