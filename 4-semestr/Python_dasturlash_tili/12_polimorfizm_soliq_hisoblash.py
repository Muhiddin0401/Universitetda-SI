class SOLIQ:
    def __init__(self, min_ih, dm):
        self.min_ih = min_ih
        self.dm = dm

    def hisobla(self):
        ds = 0
        if self.dm > 10 * self.min_ih:
            ds += (self.dm - 10 * self.min_ih) * 0.22
            self.dm = 10 * self.min_ih
        if self.dm > 5 * self.min_ih:
            ds += (self.dm - 5 * self.min_ih) * 0.16
            self.dm = 5 * self.min_ih
        if self.dm >= self.min_ih:
            ds += (self.dm - self.min_ih) * 0.09
            self.dm = self.min_ih
        return round(ds, 2)


class SOLIQ_NOGIRON(SOLIQ):
    def hisobla(self):
        ds = 0
        if self.dm > 10 * self.min_ih:
            ds += (self.dm - 10 * self.min_ih) * 0.22
            self.dm = 10 * self.min_ih
        if self.dm > 5 * self.min_ih:
            ds += (self.dm - 5 * self.min_ih) * 0.16
            self.dm = 5 * self.min_ih
        if self.dm > 4 * self.min_ih:
            ds += (self.dm - 4 * self.min_ih) * 0.09
            self.dm = 4 * self.min_ih
        return round(ds, 2)

min_ih = 1000000
dm1 = 15000000
dm2 = 15000000

soliq_oddiy = SOLIQ(min_ih, dm1)
soliq_nogiron = SOLIQ_NOGIRON(min_ih, dm2)

print("Oddiy fuqaro solig‘i:", soliq_oddiy.hisobla(), "so'm")
print("Nogiron fuqaro solig‘i:", soliq_nogiron.hisobla(), "so'm")
