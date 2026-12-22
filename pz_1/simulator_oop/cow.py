from animal import Animal


class Cow(Animal):

    def __init__(self):
        super().__init__("Корова", 4)

    def get_product(self):
        if self.age >= self.adult_age:
            return "Молоко"

        return None