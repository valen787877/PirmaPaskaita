print('hello world')
num = 20
print(num)
#Sukurkite 4 kintamuosius, kurie saugotų jūsų vardą, pavardę, gimimo metus ir šiuos metus
#(nebūtinai tikrus). Parašykite kodą, kuris pagal gimimo metus paskaičiuotų jūsų amžių ir
#naudodamas vardo ir pavardės kintamuosius atspausdintų tokį sakinį :
#"Aš esu Vardenis Pavardenis. Man yra XX metai(ų)".


vardas = "Valentinas"
pavarde = "Larionovas"
gim_metai = 1971
dabar_metai = 2026
amzius = dabar_metai - gim_metai
print(f" As esu {vardas} {pavarde}, man yra {amzius}.")

#Sukurkite du kintamuosius ir naudodamiesi funkcija random.randint(x,x)
#jiems priskirkite atsitiktines reikšmes nuo 0 iki 4. Didesnę reikšmę padalinkite
#iš mažesnės. Atspausdinkite rezultatą jį suapvalinę iki 2 skaičių po kablelio.

import random

a = random.randint(0, 4)
b = random.randint(0, 4)

print("a =", a)
print("b =", b)

didesne = max(a, b)
mazesne = min(a, b)

if mazesne == 0:
    print("negalima")
else:
    atsakymas = didesne / mazesne
    print("atsakymas:", round(atsakymas, 2))

#Sukurkite tris kintamuosius ir naudodamiesi funkcija random.randint(x,x)
#jiems priskirkite atsitiktines reikšmes nuo 0 iki 25. Raskite ir atspausdinkite
#kintąmąjį turintį vidurinę reikšmę.


import  random

a = random.randint(0, 25)
b = random.randint(0, 25)
c = random.randint(0, 25)

print("a =", a)
print("b =", b)
print("c =", c)

if (a >= b and a <= c) or (a >= c and a <= b):
    vidurine = a
elif (b >= a and b <= c) or (b >= c and b <= a):
    vidurine = b
else:
    vidurine = c
print("vidurine reiksme:", vidurine)

#Įvedami skaičiai - a, b, c –kraštinių ilgiai, trys kintamieji
#(naudokite ​random.randint(x,x)​ funkciją nuo 1 iki 10).
#Parašykite Python programą, kuri nustatytų, ar galima sudaryti trikampį ir atsakymą atspausdintų.

import random

a = random.randint(1, 10)
b = random.randint(1, 10)
c = random.randint(1, 10)

print("a =", a)
print("b =", b)
print("c =", c)

if a + b > c and a + c > b and b + c > a:
    print("galima")
else:
    print("negalima")

#Sukurkite keturis kintamuosius ir random.randint(x,x) funkcija sugeneruokite
#jiems reikšmes nuo 0 iki 2. Suskaičiuokite kiek yra nulių, vienetų ir dvejetų.
#(sprendimui masyvo nenaudoti).

import random
a = random.randint(0, 2)
b = random.randint(0, 2)
c = random.randint(0, 2)
d = random.randint(0, 2)

print("a =", a)
print("b =", b)
print("c =", c)
print("d =", d)

nuliai = 0
vienetai = 0
dvejetai = 0

if a == 0:
    nuliai += 1
elif a == 1:
    vienetai += 1
else:
    dvejetai += 1

if b == 0:
    nuliai += 1
elif b == 1:
    vienetai += 1
else:
    dvejetai += 1

if c == 0:
    nuliai += 1
elif c == 1:
    vienetai += 1
else:
    dvejetai += 1

if d == 0:
    nuliai += 1
elif d == 1:
    vienetai += 1
else:
    dvejetai += 1

print("nuliu:", nuliai)
print("vienetai:", vienetai)
print("dvejetai:", dvejetai)

#Naudokite funkcija random.randint(x,x). Sukurkite ir atspausdinkite 3
#skaičius nuo -10 iki 10. Skaičiai mažesni už 0 turi būti  laužtiniuose
#skliaustuose [], 0 -  (), didesni už 0 {}.   [-4],  (0)

import random

a = random.randint(-10, 10)
b = random.randint(-10, 10)
c = random.randint(-10, 10)
d = random.randint(-10, 10)

if a < 0:
    print(f"[{a}]")
elif a == 0:
    print(f"({a})")
else:
    print(f"{{{a}}}")

if b < 0:
    print(f"[{b}]")
elif b == 0:
    print(f"({b})")
else:
    print(f"{{{b}}}")

if c < 0:
    print(f"[{c}]")
elif a == 0:
    print(f"({c})")
else:
    print(f"{{{c}}}")


#Įmonė parduoda žvakes po 1 EUR. Perkant daugiau kaip 1000 vienetų taikoma
#3 % nuolaida, daugiau kaip 2000 vienetų- 4 % nuolaida. Parašykite programą,
#kuri skaičiuos žvakių kainą ir atspausdintų atsakymą kiek žvakių ir kokia kaina perkama.
#Žvakių kiekį generuokite random.randint(x,x) funkcija nuo 5 iki 3000.


import random

kiekis = random.randint(5, 3000)
kaina_vieneto = 1.0

if kiekis > 2000:
    nuolaida = 0.04
elif kiekis > 1000:
    nuolaida = 0.03
else:
    nuolaida = 0.0

bendra_kaina = kiekis * kaina_vieneto * (1 - nuolaida)

print(f"Perkama {kiekis} zvakiiu.")
print(f"taikoma nuolaida: {int(nuolaida * 100)}%")
print(f"bendra kaina: {bendra_kaina:.2f} eur")

#Naudokite funkcija random.randint(x,x). Sukurkite tris kintamuosius su atsitiktinėm
#reikšmėm nuo 0 iki 100. Paskaičiuokite jų aritmetinį vidurkį. Ir aritmetinį vidurkį
#atmetus tas reikšmes, kurios yra mažesnės nei 10 arba didesnės nei 90. Abu vidurkius
#atspausdinkite. Rezultatus apvalinkite iki sveiko skaičiaus.


import random

a = random.randint(0, 100)
b = random.randint(0, 100)
c = random.randint(0, 100)

print("a =", a)
print("b =", b)
print("c =", c)

vidurkis = (a + b + c) / 3

suma = 0
kiekis = 0

if 10 <= a <= 90:
    suma += a
    kiekis += 1

if 10 <= b <= 90:
    suma += b
    kiekis += 1

if 10 <= c <= 90:
    suma += c
    kiekis += 1

if kiekis > 0:
    filtruotas_vidurkis = suma / kiekis
else:
    filtruotas_vidurkis = 0

print("Aritmetinis vidurkis:", round(vidurkis))
print("Vidurkis (be < 10 ir > 90):", round(filtruotas_vidurkis))



#Padarykite skaitmeninį laikrodį, rodantį valandas, minutes ir sekundes. Valandom,
#minutėm ir sekundėm sugeneruoti panaudokite funkciją random.randint(x,x). Sugeneruokite
#skaičių nuo 0 iki 300. Tai papildomos sekundės. Skaičių pridėkite prie jau sugeneruoto laiko.
#Atspausdinkite laikrodį prieš ir po sekundžių pridėjimo ir pridedamų sekundžių skaičių.

import random

val = random.randint(0, 23)
min = random.randint(0, 59)
sek = random.randint(0, 59)

papildomos_sekundes = random.randint(0, 300)

print("Pradinis laikas:")
print(f"{val:02d}:{min:02d}:{sek:02d}")
print("Pridedamos sekundes:", papildomos_sekundes)

viso_sekundziu = val * 3600 + min * 60 + sek

viso_sekundziu += papildomos_sekundes

naujos_val = (viso_sekundziu // 3600) % 24
naujos_min = (viso_sekundziu % 3600) // 60
naujos_sek = viso_sekundziu % 60

print("Laikas po sekundziu pridejimo:")
print(f"{naujos_val:02d}:{naujos_min:02d}:{naujos_sek:02d}")


#Naudokite funkcija random.randint(x,x). Sugeneruokite 6 kintamuosius su atsitiktinem
#reikšmėm nuo 1000 iki 9999. Atspausdinkite reikšmes viename stringe, išrūšiuotas nuo
#didžiausios iki mažiausios, atskirtas tarpais. Naudoti ciklų ir masyvų NEGALIMA.

import random

a = random.randint(1000, 9999)
b = random.randint(1000, 9999)
c = random.randint(1000, 9999)
d = random.randint(1000, 9999)
e = random.randint(1000, 9999)
f = random.randint(1000, 9999)

if a < b: a, b = b, a
if a < c: a, c = c, a
if a < d: a, d = d, a
if a < e: a, e = e, a
if a < f: a, f = f, a

if b < c: b, c = c, b
if b < d: b, d = d, b
if b < e: b, e = e, d
if b < f: b, f = f, b

if c < d: c, d = d, c
if c < e: c, e = e, c
if c < f: c, f = f, c

if d < e: d, e = e, d
if d < f: d, f = f, d

if e < f: e, f = f, e

print(f"{a} {b} {c} {d} {e} {f}")
#