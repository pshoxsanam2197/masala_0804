# 6-m
def tasnifla(ismlar):
    natija = []

    for ism in ismlar:
        uzun = len(ism)
        if uzun < 3:
            natija.append("juda qisqa")
        elif uzun <= 5:
            natija.append("normal")
        else:
            natija.append("uzun")

    return natija
print(tasnifla(["Ali", "Doniyor", "Ziyod", "Noz", 'ok']))

#7-m
func = lambda a, b: (a + b)[::-1]
print(func('Salom ', 'dunyo '))

# MAP
# 1-m
sonlar = [1, 2, 3, 4, 5]
print(sonlar)

son1 = list(map(lambda x: x * 3, sonlar))
print(son1)

# 2-m
roy = ['Salom Dunyo']
print(roy)
roy1 = list(map(str.upper(), roy))
print(roy1)
