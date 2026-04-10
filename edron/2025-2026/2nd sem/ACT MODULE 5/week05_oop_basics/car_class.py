class Car_ebg:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    
    def display_car_ebg(self):
        print(self.brand, self.model, self.year)

car1_ebg = Car_ebg("Toyota", "Corolla", 2020)
car1_ebg.display_car_ebg()
