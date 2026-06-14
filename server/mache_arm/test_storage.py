import os
import sys
from storage_manager import BlockStorage

def clear_screen():
    """清屏函数，兼容 Windows 和 Linux/Mac"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_status(silo):
    """打印当前存储区的状态和操作提示"""
    clear_screen()
    status = silo.get_status()
    
    print("=" * 40)
    print(f"  存储区标签: {silo.label}")
    print(f"  基础坐标: {silo.base_pos}")
    print(f"  尺寸: {silo.width}x{silo.depth}x{silo.height} (XxZxY)")
    print("-" * 40)
    print(f"  已占用: {status['filled']} / {status['total']}")
    print("=" * 40)
    
    # 显示下一个可操作的位置
    next_store = silo.get_next_storage_pos()
    next_retrieve = silo.get_next_retrieval_pos()
    
    print("\n[操作预览]")
    if next_store:
        print(f"  📥 待放入位置 (W): 坐标 {next_store['coords']} (索引: {next_store['slot_index']})")
    else:
        print("  📥 待放入位置 (W): [已满]")
        
    if next_retrieve:
        print(f"  📤 待拿取位置 (S): 坐标 {next_retrieve['coords']} | 方块: {next_retrieve['block']}")
    else:
        print("  📤 待拿取位置 (S): [空]")
        
    print("\n" + "-" * 40)
    print("指令: [W] 放入方块  [S] 拿取方块  [Q] 退出")
    print("-" * 40)

def main():
    # 创建一个 3x3x3 的立方体存储区，底部坐标(X,Y,Z最小)设为 (100, 64, 100)
    silo = BlockStorage(
        label="main_silo", 
        base_pos=(-29, 76, 30), 
        width=8, height=2, depth=3
    )

    # 预填充一些数据以便观察拿取逻辑
    silo.mark_stored(0, "stone")      # 底层角落
    silo.mark_stored(26, "diamond")   # 顶层角落 (3*3*3-1 = 26)
    silo.store_all("iron")

    while True:
        print_status(silo)
        choice = input("\n请输入指令: ").strip().lower()
        
        if choice == 'w':
            pos = silo.get_next_storage_pos()
            if pos:
                block_name = input(f"请输入要放入 {pos['coords']} 的方块名称: ")
                silo.mark_stored(pos['slot_index'], block_name)
                print(f"✅ 成功在 {pos['coords']} 存入 '{block_name}'")
            else:
                print("❌ 存储区已满！")
            input("按回车继续...")
            
        elif choice == 's':
            pos = silo.get_next_retrieval_pos()
            if pos:
                print(f"✅ 从 {pos['coords']} 拿取了 '{pos['block']}'")
                silo.mark_retrieved(pos['slot_index'])
            else:
                print("❌ 存储区为空！")
            input("按回车继续...")
            
        elif choice == 'q':
            print("退出程序。")
            break
            
        else:
            print("⚠️ 无效指令，请重试。")
            input("按回车继续...")

if __name__ == '__main__':
    main()