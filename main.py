
def main():
    from fights.pelea import pelea, inicio_pelea
    from defaults_configs.characters_default_configs import guerrero,mago,arquero

    inicio_pelea(guerrero,arquero)
    pelea(guerrero,arquero)


main()