import random

class Dice:
    sides: int

    def __init__(self, sides=20):
        self.sides = sides

    def roll(self):
        return random.randint(1, self.sides)

class Item:
    nome: str
    bonus_forca: int
    bonus_defesa: int
    bonus_iniciativa: int

    def __init__(self, nome, bonus_forca = 0, bonus_defesa = 0, bonus_iniciativa = 0):
        self.nome = nome
        self.bonus_forca = bonus_forca
        self.bonus_defesa = bonus_defesa
        self.bonus_iniciativa = bonus_iniciativa

    def __str__(self):
        return (f"{self.nome}\n"    
                f"Forca: {self.bonus_forca}\n"
                f"Defesa: {self.bonus_defesa}\n"
                f"Iniciativa: {self.bonus_iniciativa}\n")

class Player:
    vida = 100.0
    name: str
    base_forca: int
    base_defesa: int
    base_iniciativa: int

    def __init__(self, name, dice: Dice):
        self.name = name
        self.vida = 100.0
        self.base_forca = dice.roll()
        self.base_defesa = dice.roll()
        self.base_iniciativa = dice.roll()
        self.bonus_forca = 0
        self.bonus_defesa = 0
        self.bonus_iniciativa = 0
        self.itens = []

    def total_forca(self):
        return self.base_forca + self.bonus_forca

    def total_defesa(self):
        return  self.base_defesa + self.bonus_defesa

    def total_iniciativa(self):
        return self.base_iniciativa +self.bonus_iniciativa

    def __str__(self):
        if self.itens:
            itens_str = '\n'.join([str(item) for item in self.itens])
        else:
            itens_str = 'Nenhum item equipado'
        return (f"Jogador: {self.name}\n"
                f"Vida: {self.vida}\n"
                f"Força: {self.total_forca()} ({self.base_forca}+{self.bonus_forca})\n"
                f"Defesa: {self.total_defesa()} ({self.base_defesa}+{self.bonus_defesa})\n"
                f"Iniciativa: {self.total_iniciativa()} ({self.base_iniciativa}+{self.bonus_iniciativa})\n\n"
                f"Itens:\n{itens_str}\n")

    def adicionar_item(self, item: Item):
        self.itens.append(item)
        self.bonus_forca += item.bonus_forca
        self.bonus_defesa += item.bonus_defesa
        self.bonus_iniciativa += item.bonus_iniciativa

    def remover_item(self, item: Item):
        self.itens.remove(item)
        self.bonus_forca -= item.bonus_forca
        self.bonus_defesa -= item.bonus_defesa
        self.bonus_iniciativa -= item.bonus_iniciativa

    def atacar(self, alvo):
        dano_base = self.total_forca() * 3
        reducao = alvo.total_defesa() * 2
        dano_final = max (0, dano_base - reducao)
        alvo.vida -= dano_final
        print(f'{self.name} ataca {alvo.name} causando {dano_final} de dano!'
              f'(Dano base: {dano_base}, reducao: {reducao})')

        if alvo.vida <= 0:
            alvo.vida = 0
            print(f'{self.name} foi derrotado!')

    def especial(self, alvo):
        multiplicadores = [i / 10 for i in range(5, 51)]
        multiplicador = random.choice(multiplicadores)

        dano_base = self.total_forca()
        dano_bruto = dano_base * multiplicador

        reducao = alvo.total_defesa() * 2
        dano_final = max(0, dano_bruto - reducao)

        alvo.vida -= dano_final

        print(
            f"{self.name} usa Especial em {alvo.name}!\n"
            f"Multiplicador: {multiplicador:.1f}x\n"
            f"Força base: {dano_base}\n"
            f"Dano bruto: {dano_bruto:.1f}\n"
            f"Redução por defesa: {reducao}\n"
            f"Dano final: {dano_final:.1f}\n"
        )
        if alvo.vida <= 0:
            alvo.vida = 0
            print(f"{alvo.name} foi derrotado pelo Especial!")

def combate(jogador1: Player, jogador2: Player):
    print(f"\nInício do Combate")
    print(f"{jogador1.name} vs {jogador2.name}\n")
    if jogador1.total_iniciativa() > jogador2.total_iniciativa():
        primeiro, segundo = jogador1, jogador2
    elif jogador2.total_iniciativa() > jogador1.total_iniciativa():
        primeiro, segundo = jogador2, jogador1
    else:
        primeiro, segundo = random.choice([(jogador1, jogador2), (jogador2, jogador1)])
    print(f"{primeiro.name} ataca primeiro!\n")

    primeiro.atacar(segundo)
    if segundo.vida <= 0:
        return

    segundo.atacar(primeiro)
    print(f"\nStatus após a rodada:")
    print(f"{jogador1.name}: {jogador1.vida} de vida")
    print(f"{jogador2.name}: {jogador2.vida} de vida")
















