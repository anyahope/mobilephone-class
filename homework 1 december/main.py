
#homework for first project

class MobilePhone():
    def __init__(self, brand, model, colour, shape, batterytype):
        self.brand = brand
        self.model = model
        self.colour = colour
        self.shape  = shape
        self.batterytype = batterytype

    def display(self): #display info related to the object
        print(f"""
            The phone brand is {self.brand},
            The model of the phone is {self.model},
            The colour of the phone is {self.colour},
            The shape of the phone of the phone is {self.shape},
            The batterytype of the phone is {self.batterytype}
        """)

#creating class
phone = MobilePhone('iphone', 'iphone 13', 'green', 'rectangle', 'lithium-ion battery')
phone.display()

phone_2 = MobilePhone('android', 'foldable', 'blue', 'square', 'silicon-carbon battery')
phone_2.display()