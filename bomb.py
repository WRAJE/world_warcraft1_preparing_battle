from weapon import Weapon

class Bomb(Weapon):
    def __init__(self, weapon_id):
        super().__init__(weapon_id, "bomb")
        self.used = False
    
    def use(self):
        if not self.used:
            self.used = True
            return self
        return None
    
    def __str__(self):
        return "bomb"