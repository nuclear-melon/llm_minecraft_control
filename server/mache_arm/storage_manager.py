class BlockStorage:
    def __init__(self, label, base_pos,  width=3, height = 3, depth=3):
        """
        初始化方块存储区管理器
        
        Args:
            label (str): 存储区的名称标签 (例如: "cobblestone_silo")
            base_pos (tuple): 存储区最底层的坐标 (x, y, z)
            width (int): 宽度（X轴格数）
            height (int): 存储区的高度（Y轴层数）
            depth (int): 深度（Z轴格数）
        """
        self.label = label
        self.base_pos = base_pos
        self.height = height
        self.width = width
        self.depth = depth
        
        # 总容量
        self.total_slots = height * width * depth
        
        # 初始化槽位状态: None 表示空，字符串表示方块名称
        # 索引映射逻辑：index = y*(w*d) + z*w + x
        self.slots = [None] * self.total_slots

    def _get_index(self, x_offset, y_offset, z_offset):
        """将相对偏移量转换为 slots 列表的索引"""
        if not (0 <= x_offset < self.width and 
                0 <= y_offset < self.height and 
                0 <= z_offset < self.depth):
            return -1
        # Y轴优先级最高，其次是Z，最后是X
        return y_offset * (self.width * self.depth) + z_offset * self.width + x_offset

    def _get_coords(self, index):
        """将索引转换为游戏内的实际坐标 (x, y, z)"""
        if index < 0 or index >= self.total_slots:
            return None
            
        # 逆向解析索引
        y_offset = index // (self.width * self.depth)
        remaining = index % (self.width * self.depth)
        z_offset = remaining // self.width
        x_offset = remaining % self.width
        
        bx, by, bz = self.base_pos
        return (bx + x_offset, by + y_offset, bz + z_offset)

    def get_next_retrieval_pos(self):
        """
        获取下一个待拿取方块的位置
        逻辑：Y从上往下 (height-1 -> 0)，Z从小到大，X从小到大
        """
        # 从最大的索引开始遍历（对应最高的Y层）
        for i in range(self.total_slots - 1, -1, -1):
            if self.slots[i] is not None:
                coords = self._get_coords(i)
                return {
                    "label": self.label,
                    "coords": coords,
                    "block": self.slots[i],
                    "slot_index": i
                }
        return None

    def get_next_storage_pos(self):
        """
        获取下一个待放入的空位
        逻辑：Y从下往上 (0 -> height-1)，Z从小到大，X从小到大
        """
        # 从最小的索引开始遍历（对应最低的Y层）
        for i in range(0, self.total_slots):
            if self.slots[i] is None:
                coords = self._get_coords(i)
                return {
                    "label": self.label,
                    "coords": coords,
                    "slot_index": i
                }
        return None

    def mark_retrieved(self, index):
        """标记某个位置已被拿取（置为空）"""
        if 0 <= index < self.total_slots:
            self.slots[index] = None

    def mark_stored(self, index, block_name):
        """标记某个位置已存入方块"""
        if 0 <= index < self.total_slots:
            self.slots[index] = block_name

    def store_all(self, block_name):
        """将所有空位都存入指定方块"""
        for i in range(self.total_slots):
            if self.slots[i] is None:
                self.slots[i] = block_name

    def get_status(self):
        """获取当前存储区的简要状态"""
        filled = sum(1 for s in self.slots if s is not None)
        return {
            "label": self.label,
            "total": self.total_slots,
            "filled": filled,
            "empty": self.total_slots - filled
        }

# 使用示例
if __name__ == '__main__':
    # 创建一个名为 "stone_silo" 的存储区，底部坐标 (100, 64, 100)，高 10 层
    silo = BlockStorage("stone_silo", (100, 64, 100), height=10)
    
    # 模拟存入一些方块
    silo.mark_stored(0, "stone")
    silo.mark_stored(1, "stone")
    silo.mark_stored(9, "stone") # 顶部也有一个
    
    # 1. 找下一个拿取位置（应该是顶部的索引9）
    next_take = silo.get_next_retrieval_pos()
    print(f"待拿取: {next_take}")
    
    # 2. 找下一个放入位置（应该是底部的索引2，因为0和1被占了）
    next_store = silo.get_next_storage_pos()
    print(f"待放入: {next_store}")