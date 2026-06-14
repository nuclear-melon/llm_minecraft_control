from flask import Flask, request, jsonify
from chatflow import chatflow
from mache_arm.arm_cmd_generater import CmdGenerator
import json

class MainServer:
    def __init__(self):
        # 初始化 Flask 应用
        self.app = Flask(__name__)
        # 初始化游戏助手
        self.game_assistant = chatflow()
        self.cmd_generator = CmdGenerator()
        
        # 注册路由
        self._register_routes()
    
    def _register_routes(self):
        """注册所有路由"""
        @self.app.route('/ask', methods=['POST'])
        def ask():
            return self._handle_ask()
    def _determine_action_function(self, action_data):
        """
        根据 action_data 的内容确定需要执行的 Lua 函数名。
        目前为演示目的写死返回 'lightcontrol'，日后可根据 action_data 中的键值进行逻辑判断。
        """
        # TODO: 日后扩展：根据 action_data 的具体内容（如是否存在 'light_switch' 键）来动态决定函数名
        return "lightcontrol"
    def _parse_ai_response(self, ai_response):
        """
        内部方法：解析 AI 返回的数据，拆分为 chat, action 和其他潜在字段。
        """
        # 确保输入是字典类型
        if isinstance(ai_response, str):
            try:
                parsed_data = json.loads(ai_response)
            except json.JSONDecodeError:
                return {"chat": ai_response, "action": {}}
        elif isinstance(ai_response, dict):
            parsed_data = ai_response
        else:
            return {"chat": str(ai_response), "action": {}}

        # 提取标准字段
        chat_content = parsed_data.get("chat", "")
        action_content = parsed_data.get("action", {})
        craft_target_content = parsed_data.get("craft_target", "")
        print(craft_target_content)
        arm_actions = []
        if craft_target_content:
            arm_actions = self.cmd_generator.target_to_actions(craft_target_content)
        
        
        final_action = []
        if isinstance(action_content, dict) and len(action_content) > 0:
            # 1. 确定函数名
            func_name = self._determine_action_function(action_content)
            
            if func_name:
                # 2. 构造 Lua 友好的结构：{command: "...", params: {...}}
                final_action.append({
                    "command": func_name,
                    "params": action_content # 直接将原始参数字典传给 Lua
                })
            else:
                final_action = []
        else:
            final_action = []

        final_action.extend(arm_actions)

        return {
            "chat": chat_content,
            "actions": final_action
        }


    def _handle_ask(self):
        """处理 /ask 请求的具体逻辑"""
        try:
            # 1. 接收Lua发来的JSON
            data = request.get_json()
            
            if not data:
                return jsonify({"error": "invaild JSON date"}), 400
            
            # 2. 解析数据
            player = data.get('player', 'unknown')
            question = data.get('question', '')
            print(f"收到来自 {player} 的问题：{question}")
            # 3. 调用大模型处理问题
            ai_response = self.game_assistant.get_full_result(question)
            print(f"AI返回：{ai_response}")
            parsed_result = self._parse_ai_response(ai_response)
            
            chat_response = parsed_result['chat']
            action_response = parsed_result['actions']


            # 4. 构造返回的JSON
            response_data = {
                "chat": chat_response,
                "actions": action_response,
            }
            print(f"py返回：{response_data}")
            # 5. 返回JSON
            return jsonify(response_data)
            
        except Exception as e:
            return jsonify({"error": f"failed when handle request: {str(e)}"}), 500
    
    def run(self, host='127.0.0.1', port=8000, debug=True):
        """启动服务器"""
        self.app.run(host=host, port=port, debug=debug)


    def test_parse_response(self,ai_response):
        """测试解析 AI 响应的函数"""
        parsed_result = self._parse_ai_response(ai_response)
        print(parsed_result)

# 使用示例
if __name__ == '__main__':
    server = MainServer()
    server.run()



    # 测试解析 AI 响应的函数
    # ai_response = {"chat": "I'll turn on the left light.","action": {"light_switch": "on","light_position": "left"},"craft_target":"Iron_Golem"}
    # server.test_parse_response(ai_response)