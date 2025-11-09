import random

class Player:
    def __init__(self, name, health=100, attack=10, defense=5):
        self.name = name
        self.health = health
        self.attack = attack
        self.defense = defense
        self.alive = True

    def take_damage(self, damage):
        actual_damage = max(0, damage - self.defense)
        self.health -= actual_damage
        print(f"{self.name} takes {actual_damage} damage! (HP: {self.health})")
        if self.health <= 0:
            self.alive = False
            print(f"💀 {self.name} has been defeated!")

    def deal_damage(self):
        base_damage = random.randint(self.attack - 3, self.attack + 3)
        print(f"{self.name} attacks for {base_damage} base damage!")
        return base_damage


class PvPMatch:
    def __init__(self, player1, player2):
        self.player1 = player1
        self.player2 = player2
        self.round = 1

    def fight(self):
        print(f"⚔️ Starting PvP match: {self.player1.name} vs {self.player2.name} ⚔️\n")
        while self.player1.alive and self.player2.alive:
            print(f"--- Round {self.round} ---")
            # Player 1 attacks
            damage = self.player1.deal_damage()
            self.player2.take_damage(damage)
            if not self.player2.alive:
                break

            # Player 2 attacks
            damage = self.player2.deal_damage()
            self.player1.take_damage(damage)
            if not self.player1.alive:
                break

            self.round += 1
            print()

        self.show_winner()

    def show_winner(self):
        print("\n🏁 Match Over!")
        if self.player1.alive:
            print(f"🎉 {self.player1.name} wins with {self.player1.health} HP left!")
        elif self.player2.alive:
            print(f"🎉 {self.player2.name} wins with {self.player2.health} HP left!")
        else:
            print("🤝 It's a draw!")


# Example Game Run
if __name__ == "__main__":
    player1 = Player("Knight", health=120, attack=15, defense=8)
    player2 = Player("Rogue", health=100, attack=18, defense=4)
    
    match = PvPMatch(player1, player2)
    match.fight()