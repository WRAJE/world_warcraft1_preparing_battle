from weapon import Weapon

class Sword(Weapon):
    def __init__(self, weapon_id, base_attack):
        super().__init__(weapon_id, "sword")
        self.base_attack = base_attack
        self.current_attack = int(base_attack * 0.2)  # 初始攻击力为20%
    
    def use(self):
        # 使用后攻击力变为80%
        self.current_attack = int(self.current_attack * 0.8)
        if self.current_attack <= 0:
            return None  # 剑已失效
        return self
    
    def __str__(self):
        return f"sword({self.current_attack})"