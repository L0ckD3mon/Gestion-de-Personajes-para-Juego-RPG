def atacar(fighter, enemy): # ataques durante un segundo
    enemy.heal -= (fighter.damage * fighter.atk_speed)
    if enemy.heal <= 0:
        return False
    else:
        return enemy.heal

def defender(fighter,enemy):
    fighter.heal -= (enemy.damage * enemy.atk_speed)
    if fighter.heal <= 0:
        return False
    else:
        return fighter.heal
