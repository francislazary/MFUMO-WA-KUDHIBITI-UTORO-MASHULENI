waliokosa = []

while True:
    jina = input("Andika jina (au andika mwisho kumaliza): ")
    if jina.lower() == "mwisho":
        break
    waliokosa.append(jina)
    print("Nimemuongeza:", jina)

print("Waliokosa wote:", waliokosa)
print("Jumla:", len(waliokosa))
