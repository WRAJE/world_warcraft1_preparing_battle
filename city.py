class City:
    def __init__(self, id, world):
        self.id = id
        self.world = world
        self.red_warrior = None
        self.blue_warrior = None
        self.life_elements = 0
        self.flag = None  # 'red', 'blue', or None
        self.consecutive_wins = 0  # 连续胜利次数（用于判断旗帜）
        self.last_winner = None  # 上次胜利方
    
    def add_warrior(self, warrior):
        if warrior.headquarter.color == 'red':
            self.red_warrior = warrior
        else:
            self.blue_warrior = warrior
        warrior.city = self
    
    def remove_warrior(self, warrior):
        if warrior.headquarter.color == 'red':
            self.red_warrior = None
        else:
            self.blue_warrior = None
        warrior.city = None
    
    def has_both_warriors(self):
        return self.red_warrior and self.blue_warrior
    
    def produce_life_elements(self):
        self.life_elements += 10
    
    def collect_life_elements(self, warrior):
        if warrior and self.life_elements > 0:
            warrior.headquarter.life += self.life_elements
            elements = self.life_elements
            self.life_elements = 0
            return elements
        return 0
    
    def determine_attacker(self):
        if self.flag == 'red' or (self.flag is None and self.id % 2 == 1):
            return self.red_warrior
        else:
            return self.blue_warrior
    
    def update_flag(self, winner):
        if winner == self.last_winner:
            self.consecutive_wins += 1
            if self.consecutive_wins == 2:
                self.flag = winner.headquarter.color
                self.consecutive_wins = 0
        else:
            self.last_winner = winner
            self.consecutive_wins = 1