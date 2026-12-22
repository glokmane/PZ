from crop import Crop


class Wheat(Crop):

    def __init__(self):
        super().__init__("Пшеница", 3)

    def harvest(self):
        if self.is_ready():
            return 50

        return 0