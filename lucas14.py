class Personagem:
    def __init__(self, nome, vida, ataque):
        self.nome = nome
        self.vida = vida
        self.ataque = ataque

    def atacar(self, outro_personagem):
        outro_personagem.vida -= self.ataque
        print(f"{self.nome} atacou {outro_personagem.nome} causando {self.ataque} de dano!")

    def esta_vivo(self):
        if self.vida > 0:
            print(f"{self.nome} está vivo! Vida: {self.vida}")
        else:
            print(f"{self.nome} foi derrotado!")


p1 = Personagem("Lucas",50, 10)
p2 = Personagem("Maria", 40, 12)


p1.atacar(p2)
p2.esta_vivo()

p2.atacar(p1)
p1.esta_vivo()