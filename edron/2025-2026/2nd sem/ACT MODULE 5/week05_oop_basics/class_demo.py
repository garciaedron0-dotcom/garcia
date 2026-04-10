class Person_ebg:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def display_info_ebg(self):
        print("Name:", self.name)
        print("Age:", self.age)

p1_ebg = Person_ebg("Juan", 20)
p1_ebg.display_info_ebg()
