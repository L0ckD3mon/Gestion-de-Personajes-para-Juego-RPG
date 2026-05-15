from fights.atacar_defender import atacar, defender
def inicio_pelea(fighter,enemy):
    print(f"{fighter.nombre} y {enemy.nombre} estan peleando!!")
    print(f"{fighter.nombre} tiene: {fighter.heal} de vida y una/un {fighter.weapon}! ")
    print(f"{enemy.nombre} tiene: {enemy.heal} de vida y una/un {enemy.weapon}! ")

def pelea(fighter, enemy):

    combate = True
    round = 0

    while combate:
        round += 1
        verificar_ataque = atacar(fighter,enemy)

        if verificar_ataque == False:
            print(f"Ronda {round}:")
            print(f"{fighter.nombre} ataca, {enemy.nombre} ha sido dañado, ahora tiene: {enemy.heal}")
            print(f"{fighter.nombre} ha ganado la pelea con {fighter.heal} de vida")
            break
        else:
            print(f"Ronda {round}:")
            print(f"{fighter.nombre} ataca, {enemy.nombre} ha sido dañado, ahora tiene: {enemy.heal}")

        round +=1
        verificar_defensa = defender(fighter, enemy)

        if verificar_defensa == False:
            print(f"Ronda {round}:")
            print(f"{enemy.nombre} ataca, {fighter.nombre} ha sido dañado, ahora tiene: {enemy.heal}\n")

            print(f"{enemy.nombre} ha ganado la pelea con {enemy.heal} de vida")
            break
        else:
            print(f"Ronda {round}")
            print(f"{enemy.nombre} ataca, {fighter.nombre} ha sido dañado, ahora tiene: {enemy.heal}")

