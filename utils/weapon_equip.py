def equip_weapon(fighter,weapon):
    fighter.weapon = weapon.nombre
    fighter.damage = weapon.damage
    return f"{fighter.nombre} se equipo: {weapon}"

