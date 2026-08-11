# 1 masala
meva_sabzavotlar = {
    "apple": "olma",
    "banana": "banan",
    "carrot": "sabzi",
    "potato": "kartoshka",
    "tomato": "pomidor",
    "cucumber": "bodring",
    "grape": "uzum",
    "watermelon": "tarvuz",
    "onion": "piyoz",
    "pomegranate": "anor"
}
soz = input("Inglizcha meva yoki sabzavot nomini kiriting: ").lower().strip()

if soz in meva_sabzavotlar:
    print(f"{soz} so'zining tarjimasi: {meva_sabzavotlar[soz]}")
else:
    print("Kechirasiz, ushbu so'z lug'atimizda yo'q")