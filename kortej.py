#1. Talabalar kortejiga yangi talaba qo'shish
talabalar = ("Ali", "Vali", "Hasan")

talabalar = talabalar + ("Sardor",)

print(talabalar)
#2. Yangi o'quvchini 3-o'ringa qo'shish
oquvchilar = ("Ali", "Vali", "Hasan", "Jasur")

oquvchilar = oquvchilar[:2] + ("Sardor",) + oquvchilar[2:]

print(oquvchilar)
#3. Oxirgi sportchini o'chirish
sportchilar = ("Ali", "Vali", "Hasan", "Sardor")

sportchilar = sportchilar[:-1]

print(sportchilar)
#4. 5-o'rindagi elementni o'chirish
sonlar = (10, 8, 9, 6, 5, 4, 3, 7, 2, 1)

sonlar = sonlar[:4] + sonlar[5:]

print(sonlar)
#5. 9 sonini o'chirish
sonlar = (10, 8, 9, 6, 5, 4, 3, 7, 2, 1)

sonlar = tuple(x for x in sonlar if x != 9)

print(sonlar)
#6. Kortejni o'sish tartibida chiqarish
sonlar = (10, 8, 9, 6, 5, 4, 3, 7, 2, 1)

print(tuple(sorted(sonlar)))
#7. Kortejni kamayish tartibida chiqarish
sonlar = (10, 8, 9, 6, 5, 4, 3, 7, 2, 1)

print(tuple(sorted(sonlar, reverse=True)))
#8. 5 soni nechta ekanligini aniqlash
sonlar = (10, 8, 9, 6, 5, 4, 3, 7, 2, 1)

print(sonlar.count(5))
#9. Sardor ismining indeksini topish
dostlar = ("Jasur", "Bobur", "Sardor", "Sarvar", "Muhammad")

print(dostlar.index("Sardor"))
#10. Eng katta sonni topish
sonlar = (10, 22, 3, 12, 4, 3, 32, 4)

print(max(sonlar))
#11. Eng kichik sonni topish
sonlar = (10, 22, 3, 12, 4, 3, 32, 4)

print(min(sonlar))