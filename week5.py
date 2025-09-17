class Smartphone:
    def __init__(self, brand, model, battery_capacity, price):
        self.brand = brand
        self.model = model
        self.battery_capacity = battery_capacity
        self.price = price

    def call(self, number):
        print(f"Calling {number} from {self.brand} {self.model}...")

    def display_specs(self):
        print(f"{self.brand} {self.model}: {self.battery_capacity}mAh, ${self.price}")


class FlagshipPhone(Smartphone):
    def __init__(self, brand, model, battery_capacity, price, camera_resolution):
        super().__init__(brand, model, battery_capacity, price)
        self.camera_resolution = camera_resolution

    def call(self, number):
        print(f"HD call to {number} using {self.brand} {self.model}.")

    def display_specs(self):
        super().display_specs()
        print(f"Camera: {self.camera_resolution} MP")


class BudgetPhone(Smartphone):
    def __init__(self, brand, model, battery_capacity, price, extended_battery=False):
        super().__init__(brand, model, battery_capacity, price)
        self.extended_battery = extended_battery

    def call(self, number):
        print(f"Basic call to {number} from {self.brand} {self.model}.")

    def display_specs(self):
        super().display_specs()
        print(f"Extended Battery: {self.extended_battery}")


# Instances
iphone = FlagshipPhone("Apple", "iPhone 13", 3095, 999, 12)
samsung = BudgetPhone("Samsung", "A32", 5000, 250, True)

# Method Calls
iphone.display_specs()
iphone.call("+123456789")

samsung.display_specs()
samsung.call("+987654321")
