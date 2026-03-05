# modelos/usuarios.py
from dataclasses import dataclass

@dataclass
class Usuario:
    username: str
    password: str
