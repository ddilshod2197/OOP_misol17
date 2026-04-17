class Telefon:
    def __init__(self, brend, model, batareya=100):
        self.brend = brend
        self.model = model
        self.batareya = batareya
    
    def batareya_korsat(self):
        print(f"🔋 {self.brend} {self.model} — Batareya: {self.batareya}%")
    
    def zaryadla(self, foiz):
        if foiz > 0:
            self.batareya = min(100, self.batareya + foiz)
            print(f"⚡ {foiz}% zaryadlandi. Joriy batareya: {self.batareya}%")
        else:
            print("Xato: Foiz musbat bo‘lishi kerak!")

# Test
phone = Telefon("Samsung", "Galaxy S24", 45)
phone.batareya_korsat()
phone.zaryadla(30)
phone.batareya_korsat()
