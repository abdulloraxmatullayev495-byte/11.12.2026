davlatlar = ["O'zbekiston", "Germaniya", "Kanada", "Hindiston", "Koreya", "Italiya"]

print("Mavjud ro'yxat", davlatlar)

davlatlar.pop(4)
davlatlar.pop(2)

print("Natijadagi ro'yxat", davlatlar)

davlat = input("Davlat nomini kiriting ")

if davlat in davlatlar:
    davlatlar.remove(davlat)

print("Qolgan davlatlar ro'yxati", davlatlar)