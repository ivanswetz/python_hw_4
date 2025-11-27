from dataclasses import dataclass, asdict, astuple
import json

@dataclass
class User:
    username_name: str
    username_surname: str
    age: int
    password: str

user_1 = User("John", "Doe", 22, "12345qwerty")
user_2 = User("Paul", "Miller", 41, "Sd1Sdwaokrg321md")

#Перетворення на словник
d_user_1 = asdict(user_1)
print(d_user_1)

#Перетворення на кортеж
t_user_1 = astuple(user_1)
print(t_user_1)