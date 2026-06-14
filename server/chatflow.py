import requests
import json
import uuid

class chatflow:
    def __init__(self):
        self.api_key = 'app-enEmPFPjqvmvdPpzxQhWmE0d'
        self.base_url = "http://localhost/v1"

    def get_full_result(self, query: str) -> str:
        """
        传入问题，返回完整回答
        
        Args:
            query: 要发给AI的文本
            
        Returns:
            AI的完整回答字符串
        """
        url = f"{self.base_url}/chat-messages"
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "inputs": {},
            "query": query,
            "response_mode": "streaming",  # 使用流式模式避免超时
            "user": str(uuid.uuid4())
        }
        
        try:
            response = requests.post(url, headers=headers, json=payload, stream=True, timeout=30)
            response.raise_for_status()
            
            full_answer = ""
            
            # 收集所有数据块
            for line in response.iter_lines(decode_unicode=True):
                if not line:
                    continue
                
                if line.startswith('data:'):
                    data_str = line[5:].strip()
                    if data_str and data_str != '[DONE]':
                        try:
                            data = json.loads(data_str)
                            if 'answer' in data:
                                full_answer += data['answer']
                        except:
                            pass
            
            return full_answer
            
        except Exception as e:
            return f"错误: {e}"
        
    

# 使用示例
if __name__ == "__main__":
    worker = chatflow()
    result = worker.get_full_result("天黑了怎么保护自己")
    print(result)