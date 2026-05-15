from utils.weapon_equip import equip_weapon
from utils.fighters import Guerrero,Arquero,Mago
from utils.equipments import sword,bow,mage_stick

guerrero = Guerrero("Guerrero",100)
arquero = Arquero("Guerrero",100)
mago = Mago("Guerrero",100)

equip_weapon(guerrero, sword)
equip_weapon(arquero,bow)
equip_weapon(mago,mage_stick)

