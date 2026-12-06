# 1-misol
class SANOQ_SISTEMA:
    def __init__(self, n):
        self.n = n

    def ikkilik(self):
        return self._convert_to_base(2)

    def sakkizlik(self):
        return self._convert_to_base(8)

    def onoltilik(self):
        return self._convert_to_base(16)

    def _convert_to_base(self, base):
        n = self.n
        if n == 0:
            return "0"

        raqamlar = "0123456789ABCDEF"
        natija = ""

        while n > 0:
            qoldiq = n % base
            natija = raqamlar[qoldiq] + natija
            n //= base

        return natija

n = int(input("10 likdagi sonni kiriting: "))
sanoq = SANOQ_SISTEMA(n)

print(f"Ikkilik (2) sanoq sistemasida: {sanoq.ikkilik()}")
print(f"Sakkizlik (8) sanoq sistemasida: {sanoq.sakkizlik()}")
print(f"O'n oltilik (16) sanoq sistemasida: {sanoq.onoltilik()}")
