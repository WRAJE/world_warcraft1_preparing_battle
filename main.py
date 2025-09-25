from world import World

def main():
    # 读取输入
    data = input().split()
    M, N, R, K, T = map(int, data[:5])
    
    warrior_strengths = list(map(int, input().split()))
    warrior_attacks = list(map(int, input().split()))
    
    # 创建游戏世界
    world = World(M, N, R, K, T, warrior_strengths, warrior_attacks)
    
    # 运行模拟
    world.run_simulation()

if __name__ == "__main__":
    main()