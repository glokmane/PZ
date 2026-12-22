from crop import Crop


class Potato(Crop):

    def __init__(self):
        super().__init__("Картошка", 5)

    def harvest(self):
        if self.is_ready():
            return 90

        return 0