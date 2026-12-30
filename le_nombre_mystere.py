num_essaie = 1
mystery_num = 37


while True:
    num_to_find = int(input("Ton nombre : "))

    if num_to_find > mystery_num:
        print("Trop grand")
    elif num_to_find < mystery_num:
        print("Trop petit")
    else :
        print(f"Bravo, trouvé en {num_essaie} essais")
        break   

    num_essaie += 1        