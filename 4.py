import os
os.system("cls")



class Taqvim:
    def __init__(self, yil):
        self.yil = yil

    def hijriyga(self):
        hijriy = int((self.yil - 622) * (33 / 32))
        return f"{self.yil}-Grigoriy->{hijriy} Hijriy"

    def grigoriyanga(self):
        grigoriy = int((self.yil * (32 / 33)) + 622)
        return f"{self.yil}-Hijriy->{grigoriy} Grigoriy"

    def kabisami(self):
        y = self.yil
        if (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0):
            return f"{y}-kabisa yili "
        return f"{y}-kabisa yili emas "


t1 = Taqvim(2024)
print(t1.hijriyga())
print(t1.kabisami())

t2 = Taqvim(1446)
print(t2.grigoriyanga())

print(Taqvim(2000).kabisami())
print(Taqvim(1900).kabisami())
print(Taqvim(2023).kabisami())