from chicken import Chicken
from cow import Cow
from sheep import Sheep

from wheat import Wheat
from corn import Corn
from potato import Potato

from field import Field


class Farm:

    def __init__(self):
        self.money = 100
        self.day = 1

        self.actions = 0
        self.actions_per_day = 3

        self.animal_limit = 3

        self.animals = [Chicken()]

        self.fields = [
            Field(1),
            Field(2),
            Field(3),
            Field(4),
            Field(5)
        ]

        self.seeds = {
            "wheat": 2,
            "corn": 0,
            "potato": 0
        }

    def next_day(self):
        self.day += 1
        self.actions = 0

        print("\nНаступила ночь.")
        print("Наступил новый день:", self.day)

        for animal in self.animals:
            animal.next_day()

        for field in self.fields:
            field.next_day()

    def action(self):
        self.actions += 1

        if self.actions >= self.actions_per_day:
            self.next_day()

    def water_field(self, number):
        if number < 0 or number >= len(self.fields):
            return False

        if self.fields[number].water():
            self.action()
            return True

        return False

    def harvest_field(self, number):
        if number < 0 or number >= len(self.fields):
            return False

        money = self.fields[number].harvest()

        if money > 0:
            self.money += money
            self.action()
            return True

        return False

    def feed_animal(self, number):
        if number < 0 or number >= len(self.animals):
            return False

        self.animals[number].feed()
        self.action()

        return True

    def buy_chicken(self):
        price = 50

        if self.money < price:
            return False

        if len(self.animals) >= self.animal_limit:
            return False

        self.money -= price
        self.animals.append(Chicken())

        self.action()

        return True

    def buy_cow(self):
        price = 300

        if self.money < price:
            return False

        if len(self.animals) >= self.animal_limit:
            return False

        self.money -= price
        self.animals.append(Cow())

        self.action()

        return True

    def buy_sheep(self):
        price = 200

        if self.money < price:
            return False

        if len(self.animals) >= self.animal_limit:
            return False

        self.money -= price
        self.animals.append(Sheep())

        self.action()

        return True