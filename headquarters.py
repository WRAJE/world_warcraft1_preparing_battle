from dragon import Dragon
from ninja import Ninja
from iceman import Iceman
from lion import Lion
from wolf import Wolf

class Headquarters:
    def __init__(self, color, world, life, order, warrior_strength, warrior_attack, city):
        self.color = color
        self.world = world
        self.life = life
        self.order = order
        self.warrior_strength = warrior_strength
        self.warrior_attack = warrior_attack
        self.counts = {warrior_type: 0 for warrior_type in warrior_strength.keys()}
        self.total_warriors = 0
        self.current_index = 0
        self.stopped = False
        self.warriors = []
        self.city = city  # 司令部所在的城市
    
    def create_warrior(self, warrior_type, id, strength, attack_power):
        if warrior_type == 'dragon':
            return Dragon(id, strength, attack_power, self)
        elif warrior_type == 'ninja':
            return Ninja(id, strength, attack_power, self)
        elif warrior_type == 'iceman':
            return Iceman(id, strength, attack_power, self)
        elif warrior_type == 'lion':
            return Lion(id, strength, attack_power, self)
        elif warrior_type == 'wolf':
            return Wolf(id, strength, attack_power, self)
        return None
    
    # 修复方法名：确保是 produce_warrior（单数）
    def produce_warrior(self, hour, minute):
        if self.stopped:
            return None
        
        tried = 0
        initial_index = self.current_index
        while tried < len(self.order):
            warrior_type = self.order[self.current_index]
            strength_needed = self.warrior_strength[warrior_type]
            
            if self.life >= strength_needed:
                self.life -= strength_needed
                self.total_warriors += 1
                self.counts[warrior_type] += 1
                
                # 创建武士对象
                attack_power = self.warrior_attack[warrior_type]
                warrior = self.create_warrior(
                    warrior_type, 
                    self.total_warriors, 
                    strength_needed, 
                    attack_power
                )
                
                # 添加到司令部
                self.warriors.append(warrior)
                
                # 将武士放置在司令部所在城市
                if self.city:
                    self.city.add_warrior(warrior)
                    warrior.city = self.city
                
                # 输出出生信息
                time_str = f"{hour:03d}:{minute:02d}"
                print(f"{time_str} {self.color} {warrior_type} {self.total_warriors} born")
                
                # 输出额外信息
                additional_info = warrior.get_born_message()
                if additional_info:
                    print(additional_info)
                
                self.current_index = (self.current_index + 1) % len(self.order)
                return warrior
            else:
                self.current_index = (self.current_index + 1) % len(self.order)
                tried += 1
        
        self.stopped = True
        time_str = f"{hour:03d}:{minute:02d}"
        print(f"{time_str} {self.color} headquarter stops making warriors")
        return None