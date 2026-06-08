import os
os.system("cls")

class Convertor:
    def __init__(self):
        self.en_ru = {
            'a': 'a', 'b': 'б', 'v': 'в', 'g': 'г', 'd': 'д',
            'e': 'e', 'yo': 'ё', 'zh': 'ж', 'z': 'з', 'i': 'и',
            'j': 'й', 'k': 'к', 'l': 'л', 'm': 'м', 'n': 'н',
            'o': 'o', 'p': 'п', 'r': 'p', 's': 'c', 't': 'т',
            'u': 'y', 'f': 'ф', 'h': 'x', 'ts': 'ц', 'ch': 'ч',
            'sh': 'ш', 'sch': 'щ', 'y': 'ы', 'yu': 'ю', 'ya': 'я',
            'A': 'A', 'B': 'Б', 'V': 'B', 'G': 'Г', 'D': 'Д',
            'E': 'E', 'Yo': 'Ё', 'Zh': 'Ж', 'Z': 'З', 'I': 'И',
            'J': 'Й', 'K': 'K', 'L': 'Л', 'M': 'M', 'N': 'H',
            'O': 'O', 'P': 'П', 'R': 'P', 'S': 'C', 'T': 'T',
            'U': 'Y', 'F': 'Ф', 'H': 'X', 'Ts': 'Ц', 'Ch': 'Ч',
            'Sh': 'Ш', 'Sch': 'Щ', 'Y': 'Ы', 'Yu': 'Ю', 'Ya': 'Я',
        }
        self.ru_en = {v: k for k, v in self.en_ru.items()}

    def en_to_ru(self, matn):
        natija = ""
        i = 0
        while i < len(matn):
            if i + 3 <= len(matn) and matn[i:i+3] in self.en_ru:
                natija += self.en_ru[matn[i:i+3]]
                i += 3
            elif i + 2 <= len(matn) and matn[i:i+2] in self.en_ru:
                natija += self.en_ru[matn[i:i+2]]
                i += 2
            elif matn[i] in self.en_ru:
                natija += self.en_ru[matn[i]]
                i += 1
            else:
                natija += matn[i]
                i += 1
        return natija

    def ru_to_en(self, matn):
        natija = ""
        for harf in matn:
            natija += self.ru_en.get(harf, harf)
        return natija

conv = Convertor()

print(conv.en_to_ru("Salom dunyo"))
print(conv.en_to_ru("Privet"))
print(conv.ru_to_en("Привет"))
print(conv.ru_to_en("Салом"))