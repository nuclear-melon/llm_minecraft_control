import networkx as nx
from typing import List, Any, Dict
from enum import Enum

class RelationType(Enum):
    REQUIRE = "require"   # 唯一的边类型：A require B 表示B必须在A之前

class DependencyPlanner:
    """纯依赖驱动的规划器：根据 require 关系自动排序"""
    
    def __init__(self, graph: nx.DiGraph):
        self.graph = graph
    
    def get_execution_sequence(self, goal_node: Any) -> List[Any]:
        """
        从目标节点出发，返回所有需要执行的原子动作节点（按依赖顺序）
        """
        # 1. 收集所有可达的节点（目标及其依赖）
        reachable = nx.descendants(self.graph, goal_node) | {goal_node}
        subgraph = self.graph.subgraph(reachable).copy()
        
        # 2. 拓扑排序
        try:
            topo_order = list(nx.topological_sort(subgraph))
        except nx.NetworkXUnfeasible:
            raise ValueError("依赖图中存在循环，无法规划")
        
        # 3. 过滤出原子动作节点（标记为 atomic）
        atomic_nodes = [n for n in topo_order if self.graph.nodes[n].get('type') == 'atomic']
        return atomic_nodes

class HDKGBuilder:
    """使用统一 require 关系的知识图谱构建器"""
    
    def __init__(self):
        self.graph = nx.DiGraph()
        self._build_iron_golem_knowledge()
    
    def _build_iron_golem_knowledge(self):
        """构建铁傀儡的依赖图（无 order，全靠 require 边）"""
        
        # ===== 原子动作节点（最终会被执行）=====
        # self._add_atomic_node("mine_iron", description="挖铁矿石")
        # self._add_atomic_node("smelt_iron", description="烧炼铁锭")
        # self._add_atomic_node("collect_iron_block", description="合成/收集铁块", quantity=4)
        # self._add_atomic_node("collect_pumpkin", description="收集雕刻南瓜")
        self._add_atomic_node("build_T_shape", description="摆放T形铁块")
        self._add_atomic_node("place_pumpkin_head", description="放置南瓜头")
        
        # ===== 中间节点（不执行，仅用于表达依赖）=====
        self.graph.add_node("Iron_Ingot", type="intermediate", description="铁锭")
        self.graph.add_node("Iron_Block", type="intermediate", description="铁块")
        self.graph.add_node("Carved_Pumpkin", type="intermediate", description="雕刻南瓜")
        self.graph.add_node("Iron_Golem", type="goal", description="铁傀儡")
        
        # ===== 依赖关系：A require B 表示 B 先于 A =====
        # 铁傀儡 require 铁块 和 南瓜（组装前必须拥有材料）
        self._add_require("Iron_Golem", "Iron_Block")
        self._add_require("Iron_Golem", "Carved_Pumpkin")
        self._add_require("Iron_Golem", "build_T_shape")
        self._add_require("Iron_Golem", "place_pumpkin_head")
        
        # 组装动作依赖材料
        self._add_require("build_T_shape", "Iron_Block")
        self._add_require("place_pumpkin_head", "Carved_Pumpkin")
        
        # 铁块 require 铁锭
        self._add_require("Iron_Block", "Iron_Ingot")
        # 铁锭 require 挖和烧
        self._add_require("Iron_Ingot", "mine_iron")
        self._add_require("Iron_Ingot", "smelt_iron")
        
        # 子动作之间的顺序：先挖后烧,先放铁块后放南瓜头
        self._add_require("smelt_iron", "mine_iron")
        self._add_require("place_pumpkin_head", "build_T_shape")
        
        # 收集南瓜（如果有获取动作）
        self._add_require("Carved_Pumpkin", "collect_pumpkin")
        
        # 收集铁块（如果合成铁块需要动作，这里假设collect_iron_block动作产出铁块）
        self._add_require("Iron_Block", "collect_iron_block")
    
    def _add_atomic_node(self, name: str, **attrs):
        """添加原子动作节点"""
        attrs['type'] = 'atomic'
        self.graph.add_node(name, **attrs)
    
    def _add_require(self, dependant: Any, prerequisite: Any):
        """添加依赖边：dependant 依赖于 prerequisite"""
        self.graph.add_edge(dependant, prerequisite, relation=RelationType.REQUIRE.value)
    
    def get_execution_plan(self, goal: str, reverse: bool = True) -> List[Dict]:
        """
        返回执行计划
        reverse=False: 从原料到目标（默认，执行顺序）
        reverse=True:  从目标到原料（规划展示顺序）
        """
        planner = DependencyPlanner(self.graph)
        atomic_node_names = planner.get_execution_sequence(goal)
        
        if reverse:
            atomic_node_names.reverse()
        
        plan = []
        for node_name in atomic_node_names:
            node_data = self.graph.nodes[node_name]
            plan.append({
                "action": node_name,
                "description": node_data.get('description', ''),
                "quantity": node_data.get('quantity', 1)
            })
        return plan
    
    def visualize(self, output_file: str = "hdkg.png"):
        """可视化依赖图"""
        try:
            import matplotlib.pyplot as plt
            pos = nx.spring_layout(self.graph, k=2, iterations=50)
            plt.figure(figsize=(12, 8))
            
            # 按节点类型着色
            colors = []
            for node in self.graph.nodes:
                ntype = self.graph.nodes[node].get('type', 'unknown')
                if ntype == 'atomic':
                    colors.append('#95E77E')   # 绿色：原子动作
                elif ntype == 'goal':
                    colors.append('#FF6B6B')   # 红色：目标
                else:
                    colors.append('#4ECDC4')   # 青色：中间物品
            
            nx.draw_networkx_nodes(self.graph, pos, node_color=colors, node_size=1200)
            nx.draw_networkx_edges(self.graph, pos, edge_color='gray', arrows=True, arrowsize=20)
            nx.draw_networkx_labels(self.graph, pos, font_size=8)
            plt.title("依赖图 (require 边方向: A->B 表示 A 依赖 B)")
            plt.axis('off')
            plt.tight_layout()
            plt.savefig(output_file)
            print(f"图谱保存为 {output_file}")
        except ImportError:
            print("需要安装 matplotlib")

# 使用示例
if __name__ == "__main__":
    kg = HDKGBuilder()
    plan = kg.get_execution_plan("Iron_Golem")
    print("执行计划（按顺序）:")
    for i, step in enumerate(plan, 1):
        print(f"{i}. {step['action']} - {step['description']} (数量:{step['quantity']})")

