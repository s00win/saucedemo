from dataclasses import dataclass


@dataclass
class User:
    username: str
    password: str


@dataclass
class Product:
    name: str
    price: float
