bozorlik = ["yog'", "un", "piyoz", "banan", "go'sht"]

print(bozorlik)

mahsulot = input("Sotib olingan mahsulotni kiriting: ")

if mahsulot in bozorlik:
    bozorlik.remove(mahsulot)

print("Sotib olinmagan mahsulotlar:", bozorlik)