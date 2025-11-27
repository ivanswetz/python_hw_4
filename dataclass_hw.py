from dataclasses import dataclass, asdict
from typing import List, Dict, Iterable
import json

@dataclass
class Address:
    country: str
    city: str
    street: str
    house: str
    postal_code: int

@dataclass
class ItemInfo:
    name: str
    price: int

@dataclass
class OrderItem:
    item: ItemInfo
    quantity: int

@dataclass
class UserOrder:
    user_id: int
    username: str
    address: Address
    items: List[OrderItem]

#Items storage
pc = ItemInfo(name = "Arion", price = 300)
monitor = ItemInfo(name = "LG", price = 80)
phone = ItemInfo(name = "Iphone X", price = 100)
headphones = ItemInfo(name = "BoomBox", price = 30)
power_bank = ItemInfo(name = "Elytra", price = 40)
laptop = ItemInfo(name = "Asus", price = 250)
tv = ItemInfo(name = "Samsung", price = 200)

#1st order
pc_entry_1 = OrderItem(item = pc,quantity = 12)
monitor_entry_1 = OrderItem(item = monitor,quantity = 12)
headphones_entry_1 = OrderItem(item = headphones,quantity = 12)
adress_2132 = Address(country = "UK", city = "Cambridge", street = "New Pale", house = "37", postal_code = 21544)
order_1 = UserOrder(2132, "mich21", adress_2132, [headphones_entry_1, pc_entry_1, monitor_entry_1])

#2nd order
phone_entry_1 = OrderItem(item = phone,quantity = 1)
headphones_entry_2 = OrderItem(item = headphones, quantity = 1)
adress_1146 = Address(country = "USA", city = "Denver", street = "East Street 1", house = "67", postal_code =45531)
order_2 = UserOrder(1146, "JaksonJ1", adress_1146, [phone_entry_1, headphones_entry_2])

#3rd order
laptop_entry_1 = OrderItem(item = laptop,quantity = 2)
potato_entry_1 = OrderItem(item = power_bank, quantity = 1)
adress_8724 = Address(country = "Ukraine", city = "Kyiv", street = "Kontraktova Plosha", house = "M21", postal_code =20812)
order_3 = UserOrder(8724, "MykolaUA", adress_8724, [laptop_entry_1, potato_entry_1])

orders_list = [asdict(order_1), asdict(order_2), asdict(order_3)]


with open ('orders.json', 'w') as f:
    json.dump(orders_list, f, indent=4)

with open('orders.json', 'r') as f:
    orders_list = json.load(f)

for order in orders_list:
    print(order)