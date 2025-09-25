from warrior import Warrior
from sword import Sword
from bomb import Bomb
from arrow import Arrow

class Dragon(Warrior):
    def __init__(self, id, strength, attack_power, headquarter):
        super().__init__(id, strength, attack_power, headquarter)
        self.morale = headquarter.life / strength
        weapon_id = id % 3
        if weapon_id == 0:
            self.weapons.append(Sword(weapon_id, attack_power))
        elif weapon_id == 1:
            self.weapons.append(Bomb(weapon_id))
        else:
            self.weapons.append(Arrow(weapon_id, headquarter.world.arrow_power))
    
    # 重写 get_born_message 方法
    def get_born_message(self):
        return f"Its morale is {self.morale:.2f}"