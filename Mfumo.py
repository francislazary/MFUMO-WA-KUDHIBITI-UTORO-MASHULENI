import matplotlib.pyplot as plt

waliokosa = {}

def onyesha_menu():
    print("\n--- MFUMO WA KUDHIBITI UTORO ---")
    print("1. Ingiza Mwanafunzi")
    print("2. Onyesha Graph")
    print("3. Toka")

while True:
    onyesha_menu()
    chaguo = input("Chagua namba: ")

    if chaguo == "1":
        jina = input("Jina la mwanafunzi: ")
        siku = int(input("Siku alizokosa: "))
        waliokosa[jina] = siku
        print(f"{jina} ameongezwa!")

        if siku >= 3:
            print(f"ONYO! {jina} amekosa sana!")

    elif chaguo == "2":
        if len(waliokosa) == 0:
            print("Hakuna mwanafunzi bado!")
        else:
            plt.bar(waliokosa.keys(), waliokosa.values())
            plt.title("Waliokosa Shule")
            plt.xlabel("Wanafunzi")
            plt.ylabel("Siku Walizokosa")
            plt.savefig("graph.png")
            plt.close()
            print("Graph imehifadhiwa kama graph.png! I-fungue kwenye Files!")

    elif chaguo == "3":
        print("Kwaheri Mwalimu!")
        break

    else:
        print("Chaguo sio sahihi!")
