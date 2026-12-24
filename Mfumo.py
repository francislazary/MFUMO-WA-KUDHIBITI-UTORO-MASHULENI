import matplotlib.pyplot as plt

waliokosa = {}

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
            plt.show()

    elif chaguo == "3":
        print("Kwaheri Mwalimu!")
        break
    else:
        print("Chaguo sio sahihi!")
