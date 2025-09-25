class Weapon:
    def __init__(self, weapon_id, name):
        self.id = weapon_id
        self.name = name
    
    def __str__(self):
        return self.name