from animal import Animal


class Sheep(Animal):

    def __init__(self):
        super().__init__("Овца", 3)

    def get_product(self):
        if self.age >= self.adult_age:
            return "Шерсть"

        return None