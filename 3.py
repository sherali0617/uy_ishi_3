import os
os.system("cls")


class String:
    def __init__(self, matn):
        self.matn = matn

    def to_lower(self):
        natija = ""
        for harf in self.matn:
            if 'A' <= harf <= 'Z':
                natija += chr(ord(harf) + 32)
            else:
                natija += harf
        return natija

    def to_upper(self):
        natija = ""
        for harf in self.matn:
            if 'a' <= harf <= 'z':
                natija += chr(ord(harf) - 32)
            else:
                natija += harf
        return natija

    def is_lower(self):
        for harf in self.matn:
            if 'A' <= harf <= 'Z':
                return False
        return True

    def is_upper(self):
        for harf in self.matn:
            if 'a' <= harf <= 'z':
                return False
        return True
    
s = String("Hello World")

print(s.to_lower())   
print(s.to_upper())   
print(s.is_lower())   
print(s.is_upper())   

print(String("python").is_lower()) 
print(String("PYTHON").is_upper())