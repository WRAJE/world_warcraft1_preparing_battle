from warrior import Warrior
from sword import Sword
from bomb import Bomb
from arrow import Arrow

class Ninja(Warrior):
    def __init__(self, id, strength, attack_power, headquarter):
        super().__init__(id, strength, attack_power, headquarter)
        weapon1_id = id % 3
        weapon2_id = (id + 1) % 3
        
        # 添加第一件武器
        if weapon1_id == 0:
            self.weapons.append(Sword(weapon1_id, attack_power))
        elif weapon1_id == 1:
            self.weapons.append(Bomb(weapon1_id))
        else:
            self.weapons.append(Arrow(weapon1_id, headquarter.world.arrow_power))
        
        # 添加第二件武器
        if weapon2_id == 0:
            self.weapons.append(Sword(weapon2_id, attack_power))
        elif weapon2_id == 1:
            self.weapons.append(Bomb(weapon2_id))
        else:
            self.weapons.append(Arrow(weapon2_id, headquarter.world.arrow_power))