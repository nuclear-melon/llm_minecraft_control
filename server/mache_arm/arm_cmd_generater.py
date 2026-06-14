# 改为
import sys
from pathlib import Path

# 将 server 目录添加到 Python 路径
# 获取 server 目录（当前文件的父目录）
server_dir = Path(__file__).parent.parent
sys.path.insert(0, str(server_dir))

from typing import List, Any, Dict

from HDKG_planner import graph_builder
from .storage_manager import BlockStorage


IRON_GROUND_POS = (-26,77,37)

class CmdGenerator:
    def __init__(self):
        self.builder = graph_builder.HDKGBuilder()
        self.arm_defult_pos = (-36,91,28)
        self.storage_init()
        self.nowpose = (-36,91,28)
        self.safe_y = 79
        self.action_map = {
            "place_pumpkin_head": self.place_pumpkin,
            "build_T_shape": self.build_T_shape,
        }


    def storage_init(self):
        self.iron_storage = BlockStorage("iron", (-29, 76, 30), 7, 2, 3)
        self.pumpkin_storage = BlockStorage("pumpkin", (-20,76,34), 1, 2, 4)
        self.iron_storage.store_all("iron")
        self.pumpkin_storage.store_all("pumpkin")

    def set_nowpose(self, pos):
        self.nowpose = pos

    def construction_atomic_action_from_plan(self, plan_strings: list[str]):
        """
        执行计划列表
        plan_strings: ['mine_iron', 'smelt_iron', ...]
        """
        all_actions = []
        for act in plan_strings:
            func = self.action_map.get(act["action"])
            if func:
                all_actions.extend(func())  # 直接extend，无需类型判断
            else:
                raise ValueError(f"Invalid action: {act}")
        return all_actions

    


    def make_place_action(self,src_pos, target_pos, now_pos, rpm=64):
        """构造place动作"""

        return {
            "command": "place",
            "params": {
                "src_pos": {"x": src_pos[0], "y": src_pos[1], "z": src_pos[2]},  
                "target_pos": {"x": target_pos[0], "y": target_pos[1], "z": target_pos[2]},
                "now_pos": {"x": now_pos[0], "y": now_pos[1], "z": now_pos[2]},
                "rpm": rpm
            }
        }
    
                
    
    def change_y(self,pos):
        return (pos[0], self.arm_defult_pos[1], pos[2])

    def build_T_shape(self,center_pos = IRON_GROUND_POS):
        left_pos = (center_pos[0], center_pos[1], center_pos[2] - 1)
        right_pos = (center_pos[0], center_pos[1], center_pos[2] + 1)
        down_pos = (center_pos[0], center_pos[1] - 1, center_pos[2])
        
        store_pos1 = self.iron_storage.get_next_retrieval_pos()
        self.iron_storage.mark_retrieved(store_pos1['slot_index'])
        place_down = self.make_place_action(store_pos1['coords'], down_pos, self.arm_defult_pos)
        print(place_down)


        store_pos2 = self.iron_storage.get_next_retrieval_pos()
        self.iron_storage.mark_retrieved(store_pos2['slot_index'])
        self.set_nowpose(self.change_y(down_pos))
        place_center = self.make_place_action(store_pos2['coords'], center_pos, self.nowpose)
        print(place_center)


        store_pos3 = self.iron_storage.get_next_retrieval_pos()
        self.iron_storage.mark_retrieved(store_pos3['slot_index'])
        self.set_nowpose(self.change_y(center_pos))
        place_left = self.make_place_action(store_pos3['coords'], left_pos, self.nowpose)
        print(place_left)


        store_pos4 = self.iron_storage.get_next_retrieval_pos()
        self.iron_storage.mark_retrieved(store_pos4['slot_index'])
        self.set_nowpose(self.change_y(left_pos))
        place_right = self.make_place_action(store_pos4['coords'], right_pos, self.nowpose)
        self.set_nowpose(self.change_y(right_pos))
        print(place_right)


        return [place_down,place_center, place_left, place_right]
    
    def place_pumpkin(self, target_pos = IRON_GROUND_POS):
        pumpkin_pos = (target_pos[0],target_pos[1]+1,target_pos[2])
        store_pos = self.pumpkin_storage.get_next_retrieval_pos()
        cmd = self.make_place_action(store_pos['coords'], pumpkin_pos, self.nowpose)
        print(cmd)
        return [cmd]
    
    def target_to_actions(self,target):
        plan = self.builder.get_execution_plan(target)
        actions = self.construction_atomic_action_from_plan(plan)
        return actions


if __name__ == "__main__":

    cmd_generator = CmdGenerator()    
    actions = cmd_generator.target_to_actions("Iron_Golem")
    print(actions)


        