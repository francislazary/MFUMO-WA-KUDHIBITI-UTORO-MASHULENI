import matplotlib.pyplot as plt
import os

waliokosa = {}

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
    print("3. Nani Amekosa Sana?")
    print("4. Tafuta Mwanafunzi")
    print("5. Wastani wa Utoro")
    print("6. Onyo - Waliokosa 3+")
    print("7. Toka")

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
        if len(waliokosa) == 0:
            print("Hakuna mwanafunzi bado!")
        else:
            bora = max(waliokosa, key=waliokosa.get)
            print(f"\n*** {bora} ndiye amekosa sana zaidi: siku {waliokosa[bora]} ***")
            print("\nWote kwa mpangilio:")
            for j, s in sorted(waliokosa.items(), key=lambda x: x[1], reverse=True):
                print(f"{j}: siku {s}")
    elif chaguo == "4":
        jina = input("Andika jina: ").capitalize()
        if jina in waliokosa:
            print(f"{jina} amekosa siku {waliokosa[jina]}")
        else:
            print(f"{jina} hayupo kwenye orodha")
    elif chaguo == "5":
        if len(waliokosa) == 0:
            print("Hakuna data bado!")
        else:
            jumla = sum(waliokosa.values())
            wastani = jumla / len(waliokosa)
            print(f"Wastani wa utoro: siku {wastani:.1f}")
            print(f"Jumla ya siku zote: {jumla}")
    elif chaguo == "6":
        print("--- WANAFUNZI WENYE HATARI ---")
        hatari = False
        for jina, siku in waliokosa.items():
            if siku >= 3:
                print(f"⚠️ {jina}: siku {siku} - ONYO!")
                hatari = True
        if not hatari:
            print("Hakuna mwanafunzi mwenye hatari!")
    elif chaguo =="7":
    	print("Kwaheri Mwalimu")
    	break
    else:
        print("Chaguo sio sahihi!")
