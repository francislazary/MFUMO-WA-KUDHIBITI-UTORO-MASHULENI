import matplotlib.pyplot as plt
import os

waliokosa = {}

# Soma file ukifungua app - mfumo unakumbuka
try:
    for line in open("wanafunzi.txt"):
        jina_old, siku_old = line.strip().split(",")
        waliokosa[jina_old] = int(siku_old)
except:
    pass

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
        open("wanafunzi.txt", "a").write(f"{jina},{siku}\n")
        print(f"{jina} ameongezwa na amehifadhiwa!")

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
            print("Graph imehifadhiwa kama graph.png!")

    elif chaguo == "3":
        print("Kwaheri Mwalimu!")
        break

    else:
        print("Chaguo sio sahihi!")
