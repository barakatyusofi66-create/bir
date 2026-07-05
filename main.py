class Osh:
    def __init__(self, guruch, sabzi, piyoz, gusht):
        self.guruch = guruch
        self.sabzi = sabzi
        self.piyoz = piyoz
        self.gusht = gusht

    def malumot(self):
        print(f"Guruch: {self.guruch} kg")
        print(f"Sabzi: {self.sabzi} kg")
        print(f"Piyoz: {self.piyoz} ta")
        print(f"Go'sht: {self.gusht} kg")


osh1 = Osh(1, 1, 3, 1)

osh1.malumot()