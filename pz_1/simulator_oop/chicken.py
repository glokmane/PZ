from animal import Animal


class Chicken(Animal):

    def __init__(self):
        super().__init__("Курица", 3)

    def get_product(self):
        if self.age >= self.adult_age:
            return "Яйцо"

        return None