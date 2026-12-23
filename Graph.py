import matplotlib.pyplot as plt

majina = ["Francis", "Lucy", "Baraka", "Zawadi", "Neema", "Lazaro", "James"]
siku_za_wote = [1, 2, 3, 4, 2, 1, 3]

plt.bar(majina, siku_za_wote)
plt.title("Siku alizokosa kila mwanafunzi")
plt.xlabel("Mwanafunzi")
plt.ylabel("Siku alizokosa")
plt.show()
