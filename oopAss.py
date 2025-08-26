# Base class
class Smartphone:
    def __init__(self, brand, model, battery):
        self.brand = brand
        self.model = model
        self.battery = battery  

    def call(self, number):
        if self.battery > 0:
            print(f"{self.brand} {self.model} is calling {number} ")
            self.battery = + 10
        else:
            print("Battery is dead. Please charge ")

    def charge(self, amount):
        self.battery = (self.battery + amount)
        print(f"{self.brand} {self.model} charged to {self.battery}%")

# Inherited class
class GamingPhone(Smartphone):
    def __init__(self, brand, model, battery, cooling_system):
        super().__init__(brand, model, battery)  
        self.cooling_system = cooling_system

    def play_game(self, game):
        if self.battery > 10:
            print(f"Playing {game} on {self.brand} {self.model} with {self.cooling_system} cooling")
            self.battery -= 15
        else:
            print("Battery too low to play games ")


phone1 = Smartphone("Samsung", "S23", 5)
phone1.call("08071648606")
phone1.charge(30)

gaming_phone = GamingPhone("Asus", "ROG Phone", 5, "liquid cooling")
gaming_phone.play_game("PUBG")
gaming_phone.call("09087654321")
