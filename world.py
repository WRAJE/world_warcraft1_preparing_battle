from city import City
from headquarters import Headquarters

class World:
    def __init__(self, M, N, R, K, T, warrior_strengths, warrior_attacks):
        self.M = M  # 初始生命元
        self.N = N  # 城市数量
        self.R = R  # 箭攻击力
        self.K = K  # 狮子忠诚度减少值
        self.T = T  # 最大时间
        self.warrior_strengths = warrior_strengths
        self.warrior_attacks = warrior_attacks
        self.arrow_power = R
        self.k_loyalty_decrement = K
        
        # 创建城市
        self.cities = []
        for i in range(N + 2):  # 0: 红司令部, 1-N: 城市, N+1: 蓝司令部
            self.cities.append(City(i, self))
        
        # 创建司令部
        red_order = ['iceman', 'lion', 'wolf', 'ninja', 'dragon']
        blue_order = ['lion', 'dragon', 'ninja', 'iceman', 'wolf']
        
        warrior_types = ['dragon', 'ninja', 'iceman', 'lion', 'wolf']
        warrior_strength_dict = dict(zip(warrior_types, warrior_strengths))
        warrior_attack_dict = dict(zip(warrior_types, warrior_attacks))
        
        # 修复：正确传递城市参数
        self.red_headquarter = Headquarters('red', self, M, red_order, 
                                           warrior_strength_dict, warrior_attack_dict, self.cities[0])
        self.blue_headquarter = Headquarters('blue', self, M, blue_order, 
                                            warrior_strength_dict, warrior_attack_dict, self.cities[N+1])
        
        # 设置司令部所在城市
        self.cities[0].is_red_headquarter = True
        self.cities[N+1].is_blue_headquarter = True
        
        self.minute = 0
        self.hour = 0
    
    def run_simulation(self):
        while self.hour * 60 + self.minute <= self.T:
            self.process_events()
            self.advance_time()
            # 如果双方司令部都停止生产且没有武士在移动，可以提前结束
            if (self.red_headquarter.stopped and self.blue_headquarter.stopped and
                not any(city.red_warrior or city.blue_warrior for city in self.cities[1:-1])):
                break
    
    def advance_time(self):
        self.minute += 1
        if self.minute >= 60:
            self.hour += 1
            self.minute = 0
    
    def process_events(self):
        current_minute = self.minute
        
        # 00分钟：生产武士
        if current_minute == 0:
            self.produce_warriors()
        
        # 05分钟：狮子逃跑
        elif current_minute == 5:
            self.check_lion_escape()
        
        # 10分钟：武士前进
        elif current_minute == 10:
            self.march_warriors()
        
        # 20分钟：城市生产生命元
        elif current_minute == 20:
            self.produce_city_elements()
        
        # 30分钟：武士收集生命元
        elif current_minute == 30:
            self.collect_elements()
        
        # 35分钟：射箭
        elif current_minute == 35:
            self.shoot_arrows()
        
        # 38分钟：使用炸弹
        elif current_minute == 38:
            self.use_bombs()
        
        # 40分钟：战斗
        elif current_minute == 40:
            self.fight_battles()
        
        # 50分钟：司令部报告生命元
        elif current_minute == 50:
            self.report_headquarter_life()
        
        # 55分钟：武士报告武器
        elif current_minute == 55:
            self.report_weapons()
    
    def produce_warriors(self):
        # 修复：确保调用正确的方法名
        self.red_headquarter.produce_warrior(self.hour, self.minute)
        self.blue_headquarter.produce_warrior(self.hour, self.minute)
    
    def check_lion_escape(self):
        # 检查所有狮子是否应该逃跑
        for headquarter in [self.red_headquarter, self.blue_headquarter]:
            warriors_to_remove = []
            for warrior in headquarter.warriors:
                if hasattr(warrior, 'should_escape') and warrior.should_escape():
                    print(f"{self.hour:03d}:{self.minute:02d} {warrior.headquarter.color} lion {warrior.id} ran away")
                    warrior.alive = False
                    if warrior.city:
                        warrior.city.remove_warrior(warrior)
                    warriors_to_remove.append(warrior)
            
            # 移除逃跑的狮子
            for warrior in warriors_to_remove:
                headquarter.warriors.remove(warrior)
    
    def march_warriors(self):
        # 创建新的城市状态，避免在遍历时修改
        new_city_warriors = {city.id: {'red': None, 'blue': None} for city in self.cities}
        
        # 先收集所有武士的新位置
        for city in self.cities:
            # 红方武士向东移动（城市编号增加）
            if city.red_warrior and city.id < len(self.cities) - 1:
                new_city_id = city.id + 1
                new_city_warriors[new_city_id]['red'] = city.red_warrior
                print(f"{self.hour:03d}:{self.minute:02d} red {city.red_warrior.__class__.__name__.lower()} {city.red_warrior.id} marched to city {new_city_id} with {city.red_warrior.strength} elements and force {city.red_warrior.attack_power}")
            
            # 蓝方武士向西移动（城市编号减少）
            if city.blue_warrior and city.id > 0:
                new_city_id = city.id - 1
                new_city_warriors[new_city_id]['blue'] = city.blue_warrior
                print(f"{self.hour:03d}:{self.minute:02d} blue {city.blue_warrior.__class__.__name__.lower()} {city.blue_warrior.id} marched to city {new_city_id} with {city.blue_warrior.strength} elements and force {city.blue_warrior.attack_power}")
        
        # 更新所有城市中的武士
        for city in self.cities:
            city.red_warrior = new_city_warriors[city.id]['red']
            city.blue_warrior = new_city_warriors[city.id]['blue']
            
            # 更新武士的城市属性
            if city.red_warrior:
                city.red_warrior.city = city
            if city.blue_warrior:
                city.blue_warrior.city = city
    
    def produce_city_elements(self):
        for city in self.cities[1:-1]:  # 不包括司令部
            city.produce_life_elements()
    
    def collect_elements(self):
        for city in self.cities:
            # 只有普通城市（非司令部）才收集元素
            if 0 < city.id < len(self.cities) - 1:
                if city.red_warrior and not city.blue_warrior:
                    if city.life_elements > 0:
                        city.red_warrior.headquarter.life += city.life_elements
                        print(f"{self.hour:03d}:{self.minute:02d} red {city.red_warrior.__class__.__name__.lower()} {city.red_warrior.id} earned {city.life_elements} elements for his headquarter")
                        city.life_elements = 0
                elif city.blue_warrior and not city.red_warrior:
                    if city.life_elements > 0:
                        city.blue_warrior.headquarter.life += city.life_elements
                        print(f"{self.hour:03d}:{self.minute:02d} blue {city.blue_warrior.__class__.__name__.lower()} {city.blue_warrior.id} earned {city.life_elements} elements for his headquarter")
                        city.life_elements = 0
    
    def shoot_arrows(self):
        # 实现射箭逻辑
        # 暂时留空，先确保基本功能正常
        pass
    
    def use_bombs(self):
        # 实现使用炸弹逻辑
        # 暂时留空，先确保基本功能正常
        pass
    
    def fight_battles(self):
        # 实现战斗逻辑
        # 暂时留空，先确保基本功能正常
        pass
    
    def report_headquarter_life(self):
        time_str = f"{self.hour:03d}:{self.minute:02d}"
        print(f"{time_str} {self.red_headquarter.life} elements in red headquarter")
        print(f"{time_str} {self.blue_headquarter.life} elements in blue headquarter")
    
    def report_weapons(self):
        time_str = f"{self.hour:03d}:{self.minute:02d}"
        
        # 收集所有活着的武士
        all_warriors = []
        for headquarter in [self.red_headquarter, self.blue_headquarter]:
            for warrior in headquarter.warriors:
                if warrior.alive:
                    all_warriors.append(warrior)
        
        # 按颜色和ID排序
        all_warriors.sort(key=lambda w: (w.headquarter.color, w.id))
        
        # 报告武器
        for warrior in all_warriors:
            weapons_str = warrior.get_weapons_string()
            warrior_type = warrior.__class__.__name__.lower()
            print(f"{time_str} {warrior.headquarter.color} {warrior_type} {warrior.id} has {weapons_str}")