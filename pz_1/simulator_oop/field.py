class Field:

    def __init__(self, number):
        self.number = number
        self.crop = None

    def plant(self, crop):
        if self.crop is None:
            self.crop = crop
            return True

        return False

    def water(self):
        if self.crop is not None:
            self.crop.water()
            return True

        return False

    def next_day(self):
        if self.crop is not None:
            self.crop.next_day()

    def harvest(self):
        if self.crop is None:
            return 0

        money = self.crop.harvest()

        if money > 0:
            self.crop = None

        return money