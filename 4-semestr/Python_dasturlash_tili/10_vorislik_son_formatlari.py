# 1-misol
class FLOAT_PRINT:
    def __init__(self, son):
        self.son = son

    def PM(self):
        return f"10-sanoq sistemasida P.M formati: {self.son}"

class FLOAT_PRINT2(FLOAT_PRINT):
    def PM(self):
        butun_qismi = int(self.son)
        kasr_qismi = self.son - butun_qismi

        butun_qismi_2likda = ""
        while butun_qismi > 0:
            butun_qismi_2likda = str(butun_qismi%2)+butun_qismi_2likda
            butun_qismi //= 2

        kasr_qismi_2likda = ""
        while kasr_qismi > 0 and len(kasr_qismi_2likda) < 5:
            kasr_qismi *= 2
            kasr_qismi_2likda += str(int(kasr_qismi))
            kasr_qismi -= int(kasr_qismi)

        return f"2-sanoq sistemasida P.M formati: {butun_qismi_2likda}.{kasr_qismi_2likda}"

class FLOAT_PRINT8(FLOAT_PRINT):
    def PM(self):
        raqamlar = "0123456789ABCDEF"
        butun_qismi = int(self.son)
        kasr_qismi = self.son - butun_qismi

        butun_qismi_8likda = ""
        while butun_qismi > 0:
            butun_qismi_8likda = raqamlar[butun_qismi%8]+butun_qismi_8likda
            butun_qismi //= 8

        kasr_qismi_8likda = ""
        while kasr_qismi > 0 and len(kasr_qismi_8likda) < 5:
            kasr_qismi *= 8
            kasr_qismi_8likda += raqamlar[int(kasr_qismi)]
            kasr_qismi -= int(kasr_qismi)

        return f"8-sanoq sistemasida P.M formati: {butun_qismi_8likda}.{kasr_qismi_8likda}"

class FLOAT_PRINT16(FLOAT_PRINT):
    def PM(self):
        raqamlar = "0123456789ABCDEF"
        butun_qismi = int(self.son)
        kasr_qismi = self.son - butun_qismi

        butun_qismi_16likda = ""
        if butun_qismi == 0:
            butun_qismi_16likda = "0"
        while butun_qismi > 0:
            butun_qismi_16likda = raqamlar[butun_qismi % 16] + butun_qismi_16likda
            butun_qismi //= 16

        kasr_qismi_16likda = ""
        while kasr_qismi > 0 and len(kasr_qismi_16likda) < 5:
            kasr_qismi *= 16
            kasr_qismi_16likda += raqamlar[int(kasr_qismi)]
            kasr_qismi -= int(kasr_qismi)

        return f"16-sanoq sistemasida P.M formati: {butun_qismi_16likda}.{kasr_qismi_16likda}"

print(FLOAT_PRINT(15.12).PM())
print(FLOAT_PRINT2(15.12).PM())
print(FLOAT_PRINT8(15.12).PM())
print(FLOAT_PRINT16(15.12).PM())
