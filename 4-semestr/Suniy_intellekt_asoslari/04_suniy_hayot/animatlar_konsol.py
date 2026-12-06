import random
import time

class Animat:
    def __init__(self, x, y, name):
        self.name = name
        self.x = x
        self.y = y
        self.energiya = 100

    def harakat(self, muhit):
        dx = random.choice([-1, 0, 1])
        dy = random.choice([-1, 0, 1])
        self.x = max(0, min(muhit.hajmi - 1, self.x + dx))
        self.y = max(0, min(muhit.hajmi - 1, self.y + dy))
        self.energiya -= 10

    def ovqat_yeydi(self, muhit):
        bool = False
        if muhit.ovqatlar.get((self.x, self.y)):
            self.energiya += 50
            del muhit.ovqatlar[(self.x, self.y)]
            print(f"{self.name} ({self.x}, {self.y}) katakda ovqat topdi! Energiya: {self.energiya}")
            bool = True
        return bool

class AntiAnimat(Animat):
    def ovqat_yeydi(self, muhit):
        for animat in muhit.animatlar:
            if animat.x == self.x and animat.y == self.y:
                self.energiya += 50
                muhit.animatlar.remove(animat)
                print(f"{self.name} ({self.x}, {self.y}) da joylashgan {animat.name} yeb qo'ydi! Energiya: {self.energiya}")
                return True
        return False


class Muhit:
    def __init__(self, hajmi):
        self.hajmi = hajmi
        self.ovqatlar = {}
        self.animatlar = []
        self.anti_animatlar = []

    def ovqat_qosh(self, x, y):
        self.ovqatlar[(x, y)] = True

    def animat_qosh(self, animat):
        self.animatlar.append(animat)

    def anti_animat_qosh(self, anti_animat):
        self.anti_animatlar.append((anti_animat))

    def simulyatsiya(self, qadamlar):
        for qadam in range(qadamlar):
            print(f"\nQadam {qadam + 1}:")
            for anti_animat in self.anti_animatlar:
                anti_animat.harakat(self)
                bool = anti_animat.ovqat_yeydi(self)
                if anti_animat.energiya <= 0:
                    print(f"({anti_animat.x}, {anti_animat.y}) dagi {anti_animat.name} energiyasi tugadi va o‘ldi!")
                    self.anti_animatlar.remove(anti_animat)
                else:
                    if not bool:
                        print(f"{anti_animat.name} ({anti_animat.x}, {anti_animat.y}) katakka o'tdi, Energiya: {anti_animat.energiya}")

            for animat in self.animatlar:
                animat.harakat(self)
                bool = animat.ovqat_yeydi(self)
                if animat.energiya > 0:
                    if not bool:
                        print(f"{animat.name} ({animat.x}, {animat.y}) katakka o`tdi, Energiya: {animat.energiya}")
                else:
                    print(f"({animat.x}, {animat.y}) dagi {animat.name} energiyasi tugadi va o‘ldi!")
                    self.animatlar.remove(animat)
                    if not bool and (animat in self.animatlar):
                        print(f"({animat.x}, {animat.y}) dagi {animat.name}, Energiya: {animat.energiya}")

            if random.random() < 0.5:
                x = random.randint(0, self.hajmi - 1)
                y = random.randint(0, self.hajmi - 1)
                self.ovqat_qosh(x, y)
                print(f"Yangi ovqat qo‘shildi: ({x}, {y})")
            time.sleep(1.5)

if __name__ == "__main__":
    muhit = Muhit(hajmi=5)
    anti_animat1 = AntiAnimat(2, 2, "1-tulki")
    anti_animat2 = AntiAnimat(3, 3, "2-tulki")
    muhit.anti_animat_qosh(anti_animat1)
    muhit.anti_animat_qosh(anti_animat2)
    animat1 = Animat(0, 0, "1-quyon")
    animat2 = Animat(4, 4,"2-quyon")
    muhit.animat_qosh(animat1)
    muhit.animat_qosh(animat2)
    muhit.ovqat_qosh(2, 2)
    muhit.ovqat_qosh(3, 3)
    muhit.simulyatsiya(qadamlar=11)