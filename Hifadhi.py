waliokosa = ["Francis", "Lucy", "Baraka", "Zawadi", "Neema", "Lazaro", "James"]

# 1. KUHIFADHI - tunaandika kwenye file
with open("wanafunzi.txt", "w") as f:
    for jina in waliokosa:
        f.write(jina + "\n")

print("Nimehifadhi wanafunzi 7!")

# 2. KUSOMA - tunasoma kutoka kwenye file
print("Wanafunzi niliohifadhi:")
with open("wanafunzi.txt", "r") as f:
    print(f.read())
