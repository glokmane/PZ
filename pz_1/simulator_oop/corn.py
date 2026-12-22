from crop import Crop


class Corn(Crop):

    def __init__(self):
        super().__init__("Кукуруза", 4)

    def harvest(self):
        if self.is_ready():
            return 70

        return 0