import random
from typing import Optional


class Hero:
    # Класс героя: хранит имя, здоровье и силу атаки
    def __init__(self, name: str, health: int = 100, attack_power: int = 20) -> None:
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.last_attack_was_crit: bool = False

    def attack(self, other: "Hero") -> int:
   
        # Реализован шанс критического удара 11% (урон x2)
        is_crit = random.random() < 0.11
        self.last_attack_was_crit = is_crit
        damage = self.attack_power * 2 if is_crit else self.attack_power
        other.health = max(0, other.health - damage)
        return damage

    def is_alive(self) -> bool:
        # Герой жив, если здоровье больше 0
        return self.health > 0

    def __repr__(self) -> str:
        return f"Hero(name={self.name!r}, health={self.health}, attack_power={self.attack_power})"


class Game:
    # Игра управляет двумя героями и очередностью ходов
    def __init__(self, player: Hero, computer: Hero) -> None:
        self.player = player
        self.computer = computer

    def start(self) -> str:
       
        print("=== Битва героев ===")
        print(f"Игрок: {self.player.name} (здоровье: {self.player.health}, сила: {self.player.attack_power})")
        print(f"Компьютер: {self.computer.name} (здоровье: {self.computer.health}, сила: {self.computer.attack_power})")
        print("====================")

        # Randomize who goes first
        is_player_turn = bool(random.getrandbits(1))
        print(f"Первым ходит: {'Игрок' if is_player_turn else 'Компьютер'}")

        round_num = 1
        while self.player.is_alive() and self.computer.is_alive():
            print(f"\nРаунд {round_num}")
            if is_player_turn:
                input("Нажмите Entre, чтобы атаковать...")
                dmg = self.player.attack(self.computer)
                crit_note = " (КРИТ!)" if self.player.last_attack_was_crit else ""
                print(f"{self.player.name} атакует на {dmg}{crit_note}. У {self.computer.name} осталось {self.computer.health} HP.")
            else:
                dmg = self.computer.attack(self.player)
                crit_note = " (КРИТ!)" if self.computer.last_attack_was_crit else ""
                print(f"{self.computer.name} атакует на {dmg}{crit_note}. У {self.player.name} осталось {self.player.health} HP.")

            # Next turn
            is_player_turn = not is_player_turn
            round_num += 1

        winner = self.player.name if self.player.is_alive() else self.computer.name
        print("\n=== Игра окончена ===")
        print(f"Победитель: {winner}")
        return winner


def main() -> None:
    # Точка входа: создаёт героев и запускает игру
    print("Добро пожаловать в игру 'Битва героев'!")
    player_name: str = input("Введите имя вашего героя: ").strip() or "Игрок"
    player = Hero(name=player_name, health=100, attack_power=20)

    # Computer hero can have a small random variation to make each run a bit different
    computer_attack = random.choice([18, 20, 22])
    computer = Hero(name="Компьютер", health=100, attack_power=computer_attack)

    game = Game(player=player, computer=computer)
    game.start()


if __name__ == "__main__":
    main()


