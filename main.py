tanulok=[]
with open("data.txt", "r", encoding="utf-8") as fin:
    for sor in fin:
        fin.readline()
        reszek = sor.strip().split(";")
        rekord = {
            "nev": reszek[0],
            "tantargy": reszek[1],
            "jegy": int(reszek[2])
        }
        tanulok.append(rekord)
print(tanulok)


#2. Osztályátlag
osszeg = 0
for tanulo in tanulok:
    osszeg += tanulo["jegy"]

print(f"Az osztályátlag {osszeg/len(tanulok):.2f}")

#3. Mennyi Tibi átlaga?
tibiosszeg = 0
tibidb = 0
for tanulo in tanulok:
    if tanulo["nev"] == "Tibi":
        tibiosszeg += tanulo["jegy"]
        tibidb +=1
    
print(f"Tibi átlaga: {tibiosszeg/tibidb:.2f}")




#2. Mennyi a tanulók átlaga?

atlagok = {}
nevek= []
for tanulo in tanulok:
    if tanulo["nev"] not in nevek:
        nevek.append(tanulo["nev"])

for nev in nevek:
    nevosszeg = 0 
    nevdb = 0
    for tanulo in tanulok:
        if nev ==tanulo["nev"]:
            nevosszeg += tanulo["jegy"]
            nevdb += 1
    nevatlag = nevosszeg / nevdb   
    atlagok [nev] = nevatlag        
print(atlagok)
