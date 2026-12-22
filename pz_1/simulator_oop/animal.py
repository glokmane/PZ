class Animal:

    def __init__(self, name, adult_age):
        self.name = name
        self.adult_age = adult_age
        self.age = 0
        self.satiety = 100

    def feed(self):
        self.satiety = 100

    def next_day(self):
        self.age += 1
        self.satiety -= 20