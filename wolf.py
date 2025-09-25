from warrior import Warrior

class Wolf(Warrior):
    def __init__(self, id, strength, attack_power, headquarter):
        super().__init__(id, strength, attack_power, headquarter)
        # 狼没有初始武器
    
    def seize_weapons(self, opponent):
        # 获胜时夺取对手武器（不替换已有武器）
        for weapon in opponent.weapons:
            if not self.has_weapon(type(weapon)):
                self.weapons.append(weapon)
        opponent.weapons = []