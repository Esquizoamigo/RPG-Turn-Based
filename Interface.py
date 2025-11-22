import random
import tkinter as tk
from tkinter.scrolledtext import ScrolledText


class BattleGUI:
    def __init__(self, root, player1, player2):
        self.root = root
        self.p1 = player1
        self.p2 = player2
        self.turn = self.p1 if self.p1.total_iniciativa() >= self.p2.total_iniciativa() else self.p2
        root.title("RPG - Combate")

        top_frame = tk.Frame(root)
        top_frame.pack(pady=10)

        self.p1_label = tk.Label(top_frame, text=self.format_player(self.p1), justify="left")
        self.p1_label.grid(row=0, column=0, padx=20)

        self.p2_label = tk.Label(top_frame, text=self.format_player(self.p2), justify="left")
        self.p2_label.grid(row=0, column=1, padx=20)

        self.log = ScrolledText(root, width=60, height=15, state="disabled")
        self.log.pack(pady=10)

        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Atacar", width=15, command=self.ataque).grid(row=0, column=0, padx=10)
        tk.Button(button_frame, text="Especial", width=15, command=self.especial).grid(row=0, column=1, padx=10)

        self.log_message(f"{self.turn.name} começa o combate!\n")

    def format_player(self, p):
        return (
            f"{p.name}\n"
            f"Vida: {p.vida:.1f}\n\n"
            f"Força: {p.total_forca()} (Base: {p.base_forca} | Bônus: {p.bonus_forca})\n"
            f"Defesa: {p.total_defesa()} (Base: {p.base_defesa} | Bônus: {p.bonus_defesa})\n"
            f"Iniciativa: {p.total_iniciativa()} (Base: {p.base_iniciativa} | Bônus: {p.bonus_iniciativa})\n"
        )

    def update_labels(self):
        self.p1_label.config(text=self.format_player(self.p1))
        self.p2_label.config(text=self.format_player(self.p2))

    def log_message(self, msg):
        self.log.config(state="normal")
        self.log.insert("end", msg + "\n")
        self.log.config(state="disabled")
        self.log.see("end")

    def ataque(self):
        atacante = self.turn
        defensor = self.p2 if atacante == self.p1 else self.p1

        dano_base = atacante.total_forca() * 3
        reducao = defensor.total_defesa() * 2
        dano_final = max(0, dano_base - reducao)

        defensor.vida -= dano_final

        self.log_message(
            f"{atacante.name} ataca {defensor.name}!\n"
            f"Dano base: {dano_base}\n"
            f"Redução da defesa: {reducao}\n"
            f"Dano final: {dano_final}\n"
        )

        self.end_turn(defensor)

    def especial(self):
        atacante = self.turn
        defensor = self.p2 if atacante == self.p1 else self.p1

        multiplicadores = [i / 10 for i in range(5, 51)]
        mult = random.choice(multiplicadores)

        dano_bruto = atacante.total_forca() * mult
        reducao = defensor.total_defesa() * 2
        dano_final = max(0, dano_bruto - reducao)

        defensor.vida -= dano_final

        self.log_message(
            f"{atacante.name} usa ESPECIAL em {defensor.name}!\n"
            f"Multiplicador: {mult:.1f}x\n"
            f"Dano bruto: {dano_bruto:.1f}\n"
            f"Redução da defesa: {reducao}\n"
            f"Dano final: {dano_final:.1f}\n"
        )

        self.end_turn(defensor)

    def end_turn(self, defensor):
        if defensor.vida <= 0:
            defensor.vida = 0
            self.update_labels()
            self.log_message(f"\n{defensor.name} foi derrotado!")
            return

        self.turn = self.p1 if self.turn == self.p2 else self.p2

        self.update_labels()
