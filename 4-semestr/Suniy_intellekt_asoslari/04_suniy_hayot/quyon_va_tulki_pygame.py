import random
import pygame
import time

pygame.init()

KATAKCHA_HAJMI = 40
MAYON_HAJMI = 10
EKRAN_KENG = KATAKCHA_HAJMI * MAYON_HAJMI + 200
EKRAN_BALAND = KATAKCHA_HAJMI * MAYON_HAJMI
EKRAN = pygame.display.set_mode((EKRAN_KENG, EKRAN_BALAND))
pygame.display.set_caption("Quyon va Tulki Simulyatsiyasi")

OQ = (255, 255, 255)
QORA = (0, 0, 0)
YASHIL = (0, 255, 0)
QIZIL = (255, 0, 0)
SARIQ = (255, 255, 0)
KULRANG = (169, 169, 169)

FONT = pygame.font.SysFont(None, 24)
SHRIFT = pygame.font.SysFont(None, 40)

class Quyon:
    def __init__(self, x, y):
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
            print(f"Quyon ({self.x}, {self.y}) katakda ovqat topdi! Energiya: {self.energiya}")
            bool = True
        return bool

class Tulki(Quyon):
    def ovqat_yeydi(self, muhit):
        for quyon in muhit.quyonlar:
            if quyon.x == self.x and quyon.y == self.y:
                self.energiya += 50
                muhit.quyonlar.remove(quyon)
                print(f"Tulki ({self.x}, {self.y}) da joylashgan Quyonni yeb qo'ydi! Energiya: {self.energiya}")
                break

class Muhit:
    def __init__(self, hajmi):
        self.hajmi = hajmi
        self.ovqatlar = {}
        self.quyonlar = []
        self.tulkilar = []

    def ovqat_qosh(self, x, y):
        self.ovqatlar[(x, y)] = True

    def quyon_qosh(self, quyon):
        self.quyonlar.append(quyon)

    def tulki_qosh(self, tulki):
        self.tulkilar.append(tulki)

    def maydon_chiz(self):
        EKRAN.fill(OQ)

        for qator in range(self.hajmi):
            for ustun in range(self.hajmi):
                x = ustun * KATAKCHA_HAJMI
                y = qator * KATAKCHA_HAJMI
                katak = pygame.Rect(x, y, KATAKCHA_HAJMI, KATAKCHA_HAJMI)

                emoji = ""
                fon_rangi = OQ

                for tulki in self.tulkilar:
                    if (qator, ustun) == (tulki.x, tulki.y):
                        emoji += "T"
                        fon_rangi = pygame.Color("orangered")

                for quyon in self.quyonlar:
                    if (qator, ustun) == (quyon.x, quyon.y):
                        emoji += "Q"
                        if "T" not in emoji:
                            fon_rangi = pygame.Color("dodgerblue")

                if (qator, ustun) in self.ovqatlar:
                    emoji += "O"
                    if emoji == "O":
                        fon_rangi = pygame.Color("limegreen")

                pygame.draw.rect(EKRAN, fon_rangi, katak)
                pygame.draw.rect(EKRAN, KULRANG, katak, 2)

                if emoji:
                    matn = SHRIFT.render(emoji, True, QORA)
                    matn_joyi = matn.get_rect(center=(x + KATAKCHA_HAJMI // 2, y + KATAKCHA_HAJMI // 2))
                    EKRAN.blit(matn, matn_joyi)

        legend_x = KATAKCHA_HAJMI * MAYON_HAJMI + 10
        legend_y = 20
        pygame.draw.rect(EKRAN, QORA, (legend_x - 10, 10, 180, 120), 2)
        EKRAN.blit(FONT.render("T - Tulki", True, pygame.Color("orangered")), (legend_x + 20, legend_y + 10))
        EKRAN.blit(FONT.render("Q - Quyon", True, pygame.Color("dodgerblue")), (legend_x + 20, legend_y + 40))
        EKRAN.blit(FONT.render("O - Ovqat", True, pygame.Color("limegreen")), (legend_x + 20, legend_y + 70))

        pygame.display.flip()

    def simulyatsiya(self, qadamlar):
        natija = True
        for qadam in range(qadamlar):
            print(f"\nQadam {qadam + 1}:")

            for tulki in self.tulkilar:
                tulki.harakat(self)
                print(f"Tulki ({tulki.x}, {tulki.y}) katakka o'tdi, Energiya: {tulki.energiya}")

            for quyon in self.quyonlar[:]:
                quyon.harakat(self)
                print(f"Quyon ({quyon.x}, {quyon.y}) katakka otdi, Energiya: {quyon.energiya}")

            for tulki in self.tulkilar:
                tulki.ovqat_yeydi(self)
                if tulki.energiya <= 0:
                    print(f"({tulki.x}, {tulki.y}) dagi Tulki energiyasi tugadi va o‘ldi!")
                    self.tulkilar.remove(tulki)

            if random.random() < 0.5:
                x = random.randint(0, self.hajmi - 1)
                y = random.randint(0, self.hajmi - 1)
                self.ovqat_qosh(x, y)
                print(f"Yangi ovqat qo‘shildi: ({x}, {y})")

            for quyon in self.quyonlar[:]:
                bool = quyon.ovqat_yeydi(self)
                if quyon.energiya <= 0:
                    print(f"({quyon.x}, {quyon.y}) dagi Quyon energiyasi tugadi va o‘ldi!")
                    self.quyonlar.remove(quyon)
                    if not bool and (quyon in self.quyonlar):
                        print(f"({quyon.x}, {quyon.y}) dagi Quyon, Energiya: {quyon.energiya}")

            self.maydon_chiz()
            time.sleep(3)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return

            if len(self.quyonlar) == 0:
                natija = False
                print("Simulyatsion hayotda quyonlar mag'lub bo'ldi va qirilib ketdi!!!")
                break
        if natija:
            print("Simuatsion hayotda quyonlar saqlanib qoldi!!!")

if __name__ == "__main__":
    muhit = Muhit(hajmi=5)
    tulki1 = Tulki(2, 2)
    tulki2 = Tulki(3, 3)
    muhit.tulki_qosh(tulki1)
    muhit.tulki_qosh(tulki2)
    quyon1 = Quyon(0, 0)
    quyon2 = Quyon(4, 4)
    quyon3 = Quyon(0, 4)
    quyon4 = Quyon(4, 0)
    muhit.quyon_qosh(quyon1)
    muhit.quyon_qosh(quyon2)
    muhit.quyon_qosh(quyon3)
    muhit.quyon_qosh(quyon4)
    muhit.ovqat_qosh(2, 2)
    muhit.ovqat_qosh(3, 3)
    muhit.simulyatsiya(qadamlar=11)
    pygame.quit()