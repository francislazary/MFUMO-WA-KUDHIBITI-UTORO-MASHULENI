# MKUS V25 + Python - UNGANISHO
# Mfumo wa Kudhibiti Utoro Mashuleni - Data Analysis
# Muundaji: Francis Anaely - Kwa ajili ya NM-AIST

# Data hii ni mfano wa kile MKUS inahifadhi kwenye localStorage
# Katika toleo lijalo, data itatoka moja kwa moja kutoka MKUS
mkus_data = {
    "wanafunzi": ["Anna", "John", "Neema"],
    "attendance": {
        "Anna": 18,
        "John": 10,
        "Neema": 15,
    },
    "siku_za_shule": 20,
    "mwalimu": "Mwalimu Francis",
    "mkondo": "A"
}

print(f"=== MKUS RIPOTI - Mkondo {mkus_data['mkondo']} ===")
print(f"Mwalimu: {mkus_data['mwalimu']}")
print(f"Siku za shule: {mkus_data['siku_za_shule']}")
print("--------------------------------")

watoro = []

for jina in mkus_data["wanafunzi"]:
    alikuwepo = mkus_data["attendance"][jina]
    siku = mkus_data["siku_za_shule"]
    asilimia = alikuwepo / siku * 100
    amekosa = siku - alikuwepo

    if asilimia >= 90:
        hali = "Vizuri sana"
    elif asilimia >= 75:
        hali = "Wastani - Angalia"
    else:
        hali = "UTORO - Mpe SMS Mzazi!"
        watoro.append(jina)

    print(f"{jina}: {alikuwepo}/{siku} = {asilimia:.0f}% - {hali}")

print("--------------------------------")
print(f"Jumla ya Watoro: {len(watoro)}")
if watoro:
    print(f"Watumiwe SMS: {', '.join(watoro)}")
else:
    print("Hakuna mtoro")
