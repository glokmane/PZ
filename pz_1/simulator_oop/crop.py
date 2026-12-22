class Crop:

    def __init__(self, name, grow_days):
        self.name = name
        self.age = 0
        self.grow_days = grow_days
        self.watered = False

    def water(self):
        self.watered = True

    def next_day(self):
        if self.watered:
            self.age += 1

        self.watered = False

    def is_ready(self):
        return self.age >= self.grow_days