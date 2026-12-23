# MFUMO WA MAHUDHURIO - toleo kamili

waliokosa = []

print("=== MFUMO WA MAHUDHURIO ===")
print("Andika majina, ukimaliza andika mwisho")
print("")

# 1. KUINGIZA - loop
while True:
    jina = input("Andika jina: ")
    if jina.lower() == "mwisho":
        break
    waliokosa.append(jina)
    print("Nimemuongeza:", jina)

print("")
print("=== MATOKEO ===")
print("Waliokosa wote:", waliokosa)
print("Jumla:", len(waliokosa))

# 2. KUHIFADHI - kwenye file
with open("wanafunzi.txt", "w") as f:
    for jina in waliokosa:
        f.write(jina + "\n")

print("Nimehifadhi kwenye wanafunzi.txt!")
waliokosa = {}

while True:
    jina = input("Andika jina (au mwisho): ")
    if jina.lower() == "mwisho":
        break
    siku = input(f"{jina} amekosa siku ngapi? ")
    waliokosa[jina] = int(siku)
    print(f"Nimemuongeza: {jina} - siku {siku}")

print("")
print("Waliokosa wote:", waliokosa)
print("Jumla ya siku zote:", sum(waliokosa.values()))
