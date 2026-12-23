jina = "Francis"
siku_alizokosa = 1
sababu = "Nauli"
print ("mwanafunzi",jina,"amekosa siku", siku_alizokosa, "kwa sababu ya", sababu)
siku_alizokosa = 1
if siku_alizokosa >= 3:
	print ("Huyu mwanafunzi ana hatari, anahitaji msaada  wa haraka")
else:
	print ("Huyu mwanafunzi bado yuko vizuri, endelea kumfuatilia")
	wanafunzi_waliokosa = ["Francis","Lucy", "Baraka", "Zawadi"]
	print (wanafunzi_waliokosa)
	print ("jumla ya waliokosa leo:", len(wanafunzi_waliokosa))
	wanafunzi_waliokosa. append ("Neema")
	wanafunzi_waliokosa. append ("Lazaro")
	wanafunzi_waliokosa. append ("James")
	print (wanafunzi_waliokosa)
	print ("Jumla sasa:", len(wanafunzi_waliokosa))
	for mwanafunzi in wanafunzi_waliokosa:
		print("Leo amekosa mfwatilie:", mwanafunzi)	
siku_alizokosa = 4
if siku_alizokosa >= 3:
    print("ONYO: Mwanafunzi amekosa sana!")
else:
    print("Safi: Mwanafunzi yuko vizuri")
siku_za_wote = [1, 2, 3, 4, 2, 1, 3]
jumla_ya_siku = sum(siku_za_wote)
print("Jumla ya siku zilizokoswa na wanafunzi wote:", jumla_ya_siku)
wastani = jumla_ya_siku / len(siku_za_wote)
print("Wastani wa siku zilizokoswa:", wastani)
