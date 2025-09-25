from weapon import Weapon

class Arrow(Weapon):
    def __init__(self, weapon_id, attack_power):
        super().__init__(weapon_id, "arrow")
        self.attack_power = attack_power
        self.uses_remaining = 3
    
    def use(self):
        if self.uses_remaining > 0:
            self.uses_remaining -= 1
            return self
        return None
    
    def __str__(self):
        return f"arrow({self.uses_remaining})"