import matplotlib.pyplot as plt

waliokosa = {}
try:
    for line in open("wanafunzi.txt"):
        jina_old, siku_old = line.strip().split(",")
        waliokosa[jina_old] = int(siku_old)
except:
    pass
def onyesha_menu():
    print("--- MFUMO WA SHULE ---")
    print("1. Kuongeza mwanafunzi")
    print("2. Kuona Graph")
    print("3. Kutoka")

print("Karibu Mwalimu!")

while True:
    onyesha_menu()
    chaguo = input("Chagua namba (1/2/3): ")

    if chaguo == "1":
        jina = input("Andika jina: ")
        siku = int(input(f"{jina} amekosa siku ngapi? "))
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
            plt.savefig("graph.png")
            plt.close()
            print("Graph imehifadhiwa kama graph.png! I-fungue kwenye Files!")

    elif chaguo == "3":
        print("Kwaheri Mwalimu!")
        break
    else:
        print("Chaguo sio sahihi!")
import os
print("File imehifadhiwa hapa:", os.getcwd())
open("wanafunzi.txt", "a").write(f"{jina},{siku}\n")
print("Nimemaliza kuhifadhi!")
