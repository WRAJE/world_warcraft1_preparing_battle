from warrior import Warrior

class Lion(Warrior):
    def __init__(self, id, strength, attack_power, headquarter):
        super().__init__(id, strength, attack_power, headquarter)
        self.loyalty = headquarter.life
        self.k_loyalty_decrement = headquarter.world.k_loyalty_decrement
    
    # 重写 get_born_message 方法
    def get_born_message(self):
        return f"Its loyalty is {int(self.loyalty)}"
    
    def decrease_loyalty(self):
        self.loyalty -= self.k_loyalty_decrement
    
    def should_escape(self):
        # 不在敌方司令部且忠诚度<=0时逃跑
        return (self.loyalty <= 0 and 
                self.city and 
                not (self.headquarter.color == 'red' and self.city.id == len(self.headquarter.world.cities) - 1) and
                not (self.headquarter.color == 'blue' and self.city.id == 0))