# 10-misol
class SATR:
    def __init__(self, satr):
        self.satr = satr

    def __add__(self, satr2):
        return SATR(self.satr+str(satr2))

    def almashtirish(self, eski, yangi):
        return SATR(self.satr.replace(eski, yangi))

    def __str__(self):
        return self.satr

satr = SATR("salom")
satr = satr.almashtirish("sa", "assa")
satr = satr.almashtirish("om", "omu")
satr2 = " aleykum!!!"
satr3 = satr + satr2
print(satr3)