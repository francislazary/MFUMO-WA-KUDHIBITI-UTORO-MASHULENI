# MFUMO WA MAHUDHURIO - toleo kamili V2

waliokosa = {}

print("=== MFUMO WA MAHUDHURIO ===")
print("Andika majina, ukimaliza andika mwisho")
print("")

while True:
    jina = input("Andika jina (au mwisho): ")
    if jina.lower() == "mwisho":
        break
    siku = input(f"{jina} amekosa siku ngapi? ")
    waliokosa[jina] = int(siku)
    print(f"Nimemuongeza: {jina} - siku {siku}")

print("")
print("=== MATOKEO ===")
print("Waliokosa wote:", waliokosa)
print("Jumla ya siku zote:", sum(waliokosa.values()))

# KUHIFADHI
with open("wanafunzi.txt", "w") as f:
    for jina, siku in waliokosa.items():
        f.write(f"{jina} - siku {siku}\n")

print("Nimehifadhi kwenye wanafunzi.txt!")
print("")
print("=== ONYO ===")
for jina, siku in waliokosa.items():
    if siku >= 3:
        print(f"ONYO: {jina} amekosa siku {siku} - mpigie mzazi!")
    else:
        print(f"Safi: {jina} amekosa siku {siku} tu")
