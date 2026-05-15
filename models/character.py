from abc import ABC, abstractmethod

class Character(ABC):
    @classmethod
    @abstractmethod
    def __init__(cls,nombre,heal):

        cls.nombre = nombre
        cls.heal = heal
        cls.weapon = "Manos"
        cls.damage = 1
        cls.atk_speed = 0.5


    def ulti(self):
        pass
