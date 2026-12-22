# class InvalidAmountError:
#     pass
# class Account:

#     def __init__(self, last_name, account_number, percent_count, date_open_account,balance):
#         if not isinstance(last_name, str):
#             raise ValueError("неправильный тип данных")
#         self.last_name = last_name
#         self.account_number = account_number
#         self.percent_count = percent_count
#         self.date_open_account = date_open_account
#         self.balance = balance

#     def change_owner(self, new_name):
#         if not isinstance(new_name, str):
#             return ValueError("Неккоретный тип данных")
#         if self.last_name == new_name:
#             return False
#         self.last_name = new_name
#         print("смена владельца прошла успешна")
#         return True

#     def withdraw(self, amount):
#         if not isinstance(amount,(int,float)):
#             raise InvalidAmountError
#         if amount <= 0:
#             return False
#         if self.balance < amount:
#             return False
#         self.balance -= amount
#         print("снятие выполнено")
#         return True

#     def deposit(self, amount):
#         if not isinstance(amount,(int,float)):
#             raise InvalidAmountError
#         if amount <= 0:
#             return False
#         self.balance += amount
#         print("Пополнение счета выполнено")
#         return True

#     def add_percent(self, percent):
#         if not isinstance(self.percent_count,(int,float)):
#             raise InvalidAmountError
#         if self.percent_count < 0:
#             raise InvalidAmountError
#         self.balance += self.balance*(self.percent_count/100)
#         print('Проценты начислены')
#         return True

#     def convert_dollars(self, dollar_amount):
#         if not isinstance(dollar_amount,(int,float)):
#             raise InvalidAmountError
#         if dollar_amount < 0:
#             raise InvalidAmountError
#         return self.balance // dollar_amount


# # Test 1
# account1 = Account("Alex", 100001010010101, 90, "20.01.2002", 1000)
# print(account1.change_owner("Bob"))
# print(account1.last_name)

# # Test 2
# print(account1.withdraw(10))
# print(account1.balance)

# # Test 3 
# print(account1.add_percent(90))
# print(account1.balance)

# # Test 4
# print(account1.convert_dollars(84))

        

# class Quadratic:

#     def __init__(self, a:float, b:float, c:float):
#         if a == 0:
#             raise ValueError("Не квадратичное уравнение")
#         self.a = a
#         self.b = b
#         self.c = c
#         self.d = b**2 - 4*a*c

#     def solve(self):
#         if self.d < 0:
#             print("Нет действительных корней")
#         if self.d > 0:
#             x1 = (-self.b - (self.d)**0.5) / (self.a*2)
#             x2 = (-self.b + (self.d)**0.5) / (self.a*2)
#             return x1,x2
#         if self.d == 0:
#             x3 = self.b/(2*self.a) 
#             return x3

# example = Quadratic(1,6,-7)
# print(example.solve())




# class Complex:

#     def __init__(self, real, imag):
#         self.real = real
#         self.imag = imag

#     def __add__(self, other):
#         return Complex(self.real + other.real, self.imag + other.imag)

#     def __sub__(self, other):
#         return Complex(self.real - other.real,self.imag - other.imag)

#     def __mul__(self, other):
#         real_part = self.real*other.real - self.imag * other.imag
#         imag_part = self.real * other.imag + self.imag * other.real
#         return Complex(real_part, imag_part)

#     def __repr__(self):
#         return f"Complex({self.real}, {self.imag})"

# z1 = Complex(2,3)
# z2 = complex(1,-4)

# print(z1+z2)
# print(z1 - z2)
# print(z1 * z2)




# class Vector3d:
#     def __init__(self,x0,y0,z0,x1,y1,z1):
#         self.x0 = x0
#         self.y0 = y0
#         self.z0 = z0
#         self.x1 = x1
#         self.y1 = y1
#         self.z1 = z1
#         self.x = x1 - x0
#         self.y = y1 - y0
#         self.z = z1 - z0

#     def coordinates(self):
#         return f'вектор имеет кординаты x:{self.x},y:{self.y},z{self.z}'

#     def __add__(self, other):
#         return Vector3d(0,0,0,self.x + other.x,self.y + other.y, self.z + other.z)

#     def __sub__(self, other):
#         return Vector3d(0,0,0,self.x - other.x, self.y - other.y, self.z - other.z)
    
#     def scalarmultiply(self,other):
#         return self.x * other.x + self.y * other.y + self.z * other.z

#     def vector_len(self):
#         return (self.x**2 + self.y**2 + self.z**2)**0.5

#     def cos_angle(self,other):
#         len1 = self.vector_len()
#         len2 = other.vector_len()
#         if len1 == 0 or len2 == 0:
# #             raise ValueError("Деление на ноль невозможно")
# #         return self.scalarmultiply(other)/(len1*len2)

# # # Tests
# # v1 = Vector3d(0, 0, 0, 3, 4, 0)  # вектор (3, 4, 0), длина 5
# # v2 = Vector3d(0, 0, 0, 1, 0, 0)  # вектор (1, 0, 0), длина 1

# # print(v1.coordinates())
# # print("Сумма:", v1 + v2)
# # print("Скалярное произведение:", v1.scalarmultiply(v2))  # 3
# # print("Длина v1:", v1.vector_len())                       # 5.0
# # print("Косинус угла:", v1.cos_angle(v2))                  # 0.6
# # print("Угол в градусах:", v1.cos_angle(v2)) 





# import secrets
# import random

# class PaswordManager:


#     def generate_pasword(self):
#         lowercase = "qwertyuiopasdfghjklzxcvbnm"
#         uppercase = "QWERTYUIOPASDFGHJKLZXCVBNM"
#         digits = "1234567890"

#         password = ""

#         password += secrets.choice(lowercase)
#         password += secrets.choice(uppercase)
#         password += secrets.choice(digits)

#         characters = lowercase + uppercase + digits

#         for i in range(7):
#             password += secrets.choice(characters)

#         symbols = list(password)
#         random.shuffle(symbols)
#         password = ''.join(symbols)

#         return password


#     def secure_password(self,password:str):

#         if len(password) < 10:
#             raise ValueError("Пароль должен содержать не менее 10 символов")

#         if not any(char.isupper() for char in password):
#             raise ValueError("В пароле должна быть хотя бы одна заглавная буква")

#         if not any(char.islower() for char in password):
#             raise ValueError("Должна быть хотя бы одна строчная буква")

#         if not any(char.isdigit() for char in password):
#             raise ValueError("Должна быть хотя бы одна цифра")

#         return True


# # Tests
# # manager = PaswordManager()
# # print(manager.generate_pasword())
# # print(manager.secure_password("Oq123Cpaawdwavf"))




# class Figure:

#     def __init__(self,x,y):
#         self.x = x
#         self.y = y

#     def move(self,dx,dy):
#         self.x += dx
#         self.y += dy


# import math
# class Circle(Figure):

#     def __init__(self, x, y, radius):
#         super().__init__(x, y)
#         self.radius = radius

#     def area(self):
#         return math.pi * self.radius ** 2

#     def resize(self, radius):
#         self.radius = radius
        
        
# class Rectangle(Figure):

#     def __init__(self,x,y,width,height):
#         super().__init__(x,y)
#         self.width = width
#         self.height = height

#     def area(self):
#         return self.height * self.width

#     def resize(self,width,height):
#         self.width = width
#         self.height = height


# class Square(Figure):

#     def __init__(self,x,y,side):
#         super().__init__(x,y)
#         self.side = side

#     def area(self):
#         return self.side**2 

#     def resize(self, side):
#         self.side = side


    
# # Tests

# # Circle
# # circle = Circle(0, 0, 5)

# # assert circle.x == 0
# # assert circle.y == 0
# # assert circle.radius == 5

# # circle.move(10, 20)
# # assert circle.x == 10
# # assert circle.y == 20

# # circle.resize(10)
# # assert circle.radius == 10

# # assert circle.area() == math.pi * 100


# # Rectangle
# # rectangle = Rectangle(0, 0, 5, 10)

# # assert rectangle.x == 0
# # assert rectangle.y == 0
# # assert rectangle.width == 5
# # assert rectangle.height == 10

# # rectangle.move(3, 4)
# # assert rectangle.x == 3
# # assert rectangle.y == 4

# # rectangle.resize(20, 30)
# # assert rectangle.width == 20
# # assert rectangle.height == 30

# # assert rectangle.area() == 600


# # Square
# # square = Square(0, 0, 5)

# # assert square.x == 0
# # assert square.y == 0
# # assert square.side == 5

# # square.move(7, 8)
# # assert square.x == 7
# # assert square.y == 8

# # square.resize(10)
# # assert square.side == 10

# # assert square.area() == 100






# class Delivery:
#     def __init__(self,name_thing, amount,price, sender, recepient, date_of_order):
#         self.name_thing = name_thing
#         self.amount = amount
#         self.price = price
#         self.sender = sender
#         self.recepient = recepient
#         self.date_of_order = date_of_order

#     def cost(self):
#         return self.amount * self.price

# delivery = Delivery("Телефон", 500,20000, "Магазин", "Иван", "14.09.2026")
# print(delivery.cost())

# class Group:
#     def __init__(self,number):
#         self.number = number
#         self.deliveries = []

#     def add_delivery(self,delivery):
#         self.deliveries.append(delivery)

#     def total_cost(self):
#         total = 0

#         for delivery in self.deliveries:
#             total += delivery.cost()

#         return total





# #TESTS

# delivery = Delivery(
#     "Телефон",
#     500,
#     20000,
#     "Магазин",
#     "Иван",
#     "14.09.2026"
# )

# assert delivery.name_thing == "Телефон"
# assert delivery.amount == 500
# assert delivery.price == 20000
# assert delivery.sender == "Магазин"
# assert delivery.recepient == "Иван"
# assert delivery.date_of_order == "14.09.2026"
# assert delivery.cost() == 500 * 20000


# delivery1 = Delivery(
#     "Телефон",
#     2,
#     20000,
#     "Магазин",
#     "Иван",
#     "14.09.2026"
# )

# delivery2 = Delivery(
#     "Ноутбук",
#     1,
#     50000,
#     "Магазин",
#     "Пётр",
#     "14.09.2026"
# )

# group = Group(1)

# assert group.number == 1
# assert len(group.deliveries) == 0

# group.add_delivery(delivery1)
# group.add_delivery(delivery2)

# assert len(group.deliveries) == 2


# assert delivery1.cost() == 40000
# assert delivery2.cost() == 50000

# assert group.total_cost() == 90000


# print("успешно")



import json
from datetime import datetime
class Student:

    def __init__(self, id, last_name, first_name, patronymic, date_of_birth, address, phone_number, faculty, course, group, mean_grade):
        self.id = id
        self.last_name = last_name
        self.first_name = first_name
        self.patronymic = patronymic
        self.date_of_birth = date_of_birth
        self.address = address
        self.phone_number = phone_number
        self.faculty = faculty
        self.course = course
        self.group = group
        self.mean_grade = mean_grade

    def stipendia(self):
        if self.mean_grade == 5.0:
            return 3300
        elif self.mean_grade >= 4.0:
            return 2500
        else:
            return 0

    def to_dict(self):
        return {'id': self.id,
                'last_name': self.last_name,
                'first_name': self.first_name,
                'patronymic': self.patronymic,
                'date_of_birth': self.date_of_birth.isoformat(),
                'address': self.address,
                'phone_number': self.phone_number,
                'faculty': self.faculty,
                'course': self.course,
                'group': self.group,
                'mean_grade': self.mean_grade
        }

    @classmethod
    def from_dict(cls,data):
        return cls(
            id=data['id'],
            last_name=data['last_name'],
            first_name=data['first_name'],
            patronymic=data['patronymic'],
            date_of_birth=datetime.fromisoformat(data['date_of_birth']),
            address=data['address'],
            phone_number=data['phone_number'],
            faculty=data['faculty'],
            course=data['course'],
            group=data['group'],
            mean_grade=data['mean_grade']
        )
        
students = [
    Student(1, "Иванов", "Иван", "Иванович", datetime(1998, 1, 1), "Москва", "123456789", "Факультет А", 3, "Г-1", 4.5),
    Student(2, "Петров", "Петр", "Петрович", datetime(1995, 2, 2), "Санкт-Петербург", "987654321", "Факультет Б", 2, "Г-2", 3.8),
    Student(3, "Сидорова", "Анна", "Андреевна", datetime(2000, 5, 15), "Казань", "555121314", "Факультет В", 4, "Г-1", 4.9)
]

with open('students.json','w') as f:
    json.dump([s.to_dict() for s in students], f, indent=2)

with open('students.json', 'r') as f:
    data = json.load(f)
    students_from_json = [Student.from_dict(item) for item in data]

print("Студенты факультета А:")
for student in students_from_json:
    if student.faculty == "Факультет А":
        print(f"{student.last_name} {student.first_name}")

print("\nСтуденты, родившиеся после 2000 года:")
for student in students_from_json:
    if student.date_of_birth.year > 1997:
        print(f"{student.last_name} {student.first_name}")