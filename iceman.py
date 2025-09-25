from warrior import Warrior
from sword import Sword
from bomb import Bomb
from arrow import Arrow

class Iceman(Warrior):
    def __init__(self, id, strength, attack_power, headquarter):
        super().__init__(id, strength, attack_power, headquarter)
        self.steps = 0
        weapon_id = id % 3
        if weapon_id == 0:
            self.weapons.append(Sword(weapon_id, attack_power))
        elif weapon_id == 1:
            self.weapons.append(Bomb(weapon_id))
        else:
            self.weapons.append(Arrow(weapon_id, headquarter.world.arrow_power))
    
    def march(self, target_city):
        super().march(target_city)
        self.steps += 1
        # 每两步减少生命值，增加攻击力
        if self.steps % 2 == 0:
            self.strength = max(1, self.strength - 9)
            self.attack_power += 20