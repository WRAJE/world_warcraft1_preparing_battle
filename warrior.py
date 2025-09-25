class Warrior:
    def __init__(self, id, strength, attack_power, headquarter):
        self.id = id
        self.strength = strength
        self.attack_power = attack_power
        self.headquarter = headquarter
        self.city = None
        self.weapons = []
        self.alive = True
    
    def march(self, target_city):
        if self.city:
            self.city.remove_warrior(self)
        self.city = target_city
        target_city.add_warrior(self)
    
    def get_weapons_string(self):
        if not self.weapons:
            return "no weapon"
        return ",".join(str(weapon) for weapon in self.weapons)
    
    def has_weapon(self, weapon_type):
        return any(isinstance(weapon, weapon_type) for weapon in self.weapons)
    
    def get_weapon(self, weapon_type):
        for weapon in self.weapons:
            if isinstance(weapon, weapon_type):
                return weapon
        return None
    
    # 添加 get_born_message 方法
    def get_born_message(self):
        return ""  # 基类返回空字符串，子类可以重写