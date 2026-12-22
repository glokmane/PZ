from farm import Farm


def show_farm(farm):
    print("\n==============================")
    print("       СИМУЛЯТОР ФЕРМЕРА")
    print("==============================")

    print("День:", farm.day)
    print("Монеты:", farm.money)
    print("Действия:", farm.actions, "/", farm.actions_per_day)

    print("\nЖивотные:")

    for i, animal in enumerate(farm.animals):
        print(
            i + 1,
            "-",
            animal.name,
            "| Возраст:", animal.age,
            "| Сытость:", animal.satiety
        )

    print("\nПоля:")

    for field in farm.fields:

        if field.crop is None:
            print(field.number, "- пусто")

        else:
            crop = field.crop

            print(
                field.number,
                "-",
                crop.name,
                "| Рост:", crop.age, "/", crop.grow_days,
                "| Полито:", crop.watered
            )


def show_menu():
    print("\n==============================")
    print("Что хотите сделать?")
    print("==============================")

    print("1 - Полить поле")
    print("2 - Собрать урожай")
    print("3 - Покормить животное")
    print("4 - Купить курицу")
    print("5 - Купить корову")
    print("6 - Купить овцу")
    print("7 - Закончить день")
    print("0 - Выйти")


def water_field(farm):
    try:
        number = int(input("Введите номер поля: "))

        if farm.water_field(number - 1):
            print("Поле полито.")
        else:
            print("Нельзя полить это поле.")

    except ValueError:
        print("Введите число.")


def harvest_field(farm):
    try:
        number = int(input("Введите номер поля: "))

        if farm.harvest_field(number - 1):
            print("Урожай собран!")
        else:
            print("Урожай ещё не созрел.")

    except ValueError:
        print("Введите число.")


def feed_animal(farm):
    try:
        number = int(input("Введите номер животного: "))

        if farm.feed_animal(number - 1):
            print("Животное покормлено.")
        else:
            print("Такого животного нет.")

    except ValueError:
        print("Введите число.")


def buy_chicken(farm):
    if farm.buy_chicken():
        print("Курица куплена!")

    else:
        print("Не удалось купить курицу.")
        print("Возможно, не хватает денег или нет места.")


def buy_cow(farm):
    if farm.buy_cow():
        print("Корова куплена!")

    else:
        print("Не удалось купить корову.")
        print("Возможно, не хватает денег или нет места.")


def buy_sheep(farm):
    if farm.buy_sheep():
        print("Овца куплена!")

    else:
        print("Не удалось купить овцу.")
        print("Возможно, не хватает денег или нет места.")


def main():

    farm = Farm()

    while True:

        if farm.money >= 100000:
            print("\n==============================")
            print("       ПОБЕДА!")
            print("==============================")
            print("Ты заработал 100000 монет!")
            print("Дней прошло:", farm.day)
            break

        show_farm(farm)
        show_menu()

        choice = input("\nВаш выбор: ")

        if choice == "1":
            water_field(farm)

        elif choice == "2":
            harvest_field(farm)

        elif choice == "3":
            feed_animal(farm)

        elif choice == "4":
            buy_chicken(farm)

        elif choice == "5":
            buy_cow(farm)

        elif choice == "6":
            buy_sheep(farm)

        elif choice == "7":
            farm.next_day()

        elif choice == "0":
            print("\nИгра завершена.")
            break

        else:
            print("\nНеизвестная команда.")


if __name__ == "__main__":
    main()