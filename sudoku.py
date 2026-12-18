# 1'den 9'a kadar rakamları kontrol eden fonksiyon
def checkset(digs):
    return sorted(list(digs)) == [str(x) for x in range(1, 10)]

# Sudoku satırlarını al
rows = []

for r in range(9):
    satir = input("Satır #" + str(r + 1) + ": ")
    rows.append(satir)

ok = True

# Tüm satırları kontrol et
for r in range(9):
    if not checkset(rows[r]):
        ok = False

# Tüm sütunları kontrol et
if ok:
    for c in range(9):
        sutun = ""
        for r in range(9):
            sutun += rows[r][c]

        if not checkset(sutun):
            ok = False

# Tüm 3x3 kareleri kontrol et
if ok:
    for r in range(0, 9, 3):
        for c in range(0, 9, 3):
            kare = ""

            for i in range(3):
                for j in range(3):
                    kare += rows[r+i][c+j]

            if not checkset(kare):
                ok = False

# Sonucu yazdır
if ok:
    print("Evet")
else:
    print("Hayır")
