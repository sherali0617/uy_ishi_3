import os
os.system("cls")

class Talaba:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Kurs:
    def __init__(self, kurs_name, kurs_teacher):
        self.kurs_name = kurs_name
        self.kurs_teacher = kurs_teacher
        self.talabalar_soni = 0
        self.talabalar = []

    def add(self, talaba):
        self.talabalar.append(talaba)
        self.talabalar_soni += 1

    def delete(self, talaba):
        if talaba in self.talabalar:
            self.talabalar.remove(talaba)
            self.talabalar_soni -= 1
            print(f"{talaba.name} kursdan chiqarildi")
        else:
            print(f"{talaba.name} kursda topilmadi")

    def info_kurs(self):
        print(f"\nKurs: {self.kurs_name} | O'qituvchi: {self.kurs_teacher} | Talabalar soni: {self.talabalar_soni}")
        for t in self.talabalar:
            print(f"{t.name}-{t.age} yosh")

talabalar = [
    Talaba("Ali", 20), Talaba("Vali", 21), Talaba("Guli", 19),
    Talaba("Sardor", 22), Talaba("Malika", 20), Talaba("Jasur", 21),
    Talaba("Nilufar", 19), Talaba("Bobur", 23), Talaba("Kamola", 20),
    Talaba("Sherzod", 22), Talaba("Dildora", 21), Talaba("Ulugbek", 20),
    Talaba("Munira", 19), Talaba("Firdavs", 22), Talaba("Zulfiya", 21),
    Talaba("Otabek", 20), Talaba("Sabohat", 19), Talaba("Mirzo", 23),
    Talaba("Lobar", 20), Talaba("Sanjar", 21)
]

python_kursi = Kurs("Python", "Mirjamol")
django_kursi = Kurs("Django", "Begaliyev Sherali")

for i in talabalar[:10]:
    python_kursi.add(i)

for i in talabalar[10:]:
    django_kursi.add(i)

python_kursi.delete(talabalar[0]) 
django_kursi.delete(talabalar[10]) 

python_kursi.info_kurs()
django_kursi.info_kurs()