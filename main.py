from Classes import *
from Interface import *

if __name__ == "__main__":

    dado = Dice(20)
    p1 = Player("João", dado)
    p2 = Player("Maria", dado)

    espada = Item('Espada longa', bonus_forca = 5)
    escudo = Item('Escudo de madeira', bonus_defesa = 3)
    bota = Item('Botas de couro', bonus_iniciativa= 2)

    p1.adicionar_item(espada)
    p1.adicionar_item(escudo)

    p2.adicionar_item(espada)
    p2.adicionar_item(bota)

    print(p1)
    print(p2)

    root = tk.Tk()
    BattleGUI(root, p1, p2)
    root.mainloop()

