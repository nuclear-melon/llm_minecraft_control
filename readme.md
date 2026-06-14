# HDKG-Guided Minecraft Iron Golem Construction with LLM
- 基于层次化有向知识图谱（HDKG）和大语言模型（LLM）的Minecraft智能体，实现自然语言驱动的铁傀儡自主搭建。

## 项目简介
- 本项目实现了一个能够理解自然语言指令，并通过LLM语义解析、知识图谱规划、机械臂精确执行的完整智能体系统。支持如“造一个铁傀儡”这样的高层任务，自动生成并执行原子动作序列。


![alt text](doc/封面.png)
- （图片来自image-2）  
- 演示视频B站链接 https://www.bilibili.com/video/BV1n6JP6cEj3/?spm_id_from=333.1387.upload.video_card.click&vd_source=40f2c89acd504ad15c3b417667771151


### 核心结构
1. HDKG规划：参考哈工深Optimus-1 Minecraft智能体论文中的规划方法，基于依赖关系图自动推导执行顺序
下图为铁傀儡合成链示意图谱，由于机械臂暂时还不能进行铁锭/铁块/南瓜的获取与合成，因此实际执行的只有两步放置指令
![alt text](doc/HDGK知识图谱.png)


2. LLM意图解析：将自然语言目标映射为图查询目标节点。通过dify工作流进行提示词设计与JSON格式化输出，JSON支持三个数据通道：普通聊天内容、LLM直接动作指令（如开关灯这样的简单指令）、以及长时序合成/建造目标，用于图搜索与多步动作序列构建
- 提示词可参考下方dify工作流中的设定
- ![alt text](doc/llm_prompt.png)


3. 原子动作映射：自动展开依赖链,对每个子目标再进行向原子动作的映射，最终转化为可执行的机械臂指令

4. 模块化设计：知识图谱、规划器、执行器分离，易于扩展新任务（目前还支持开关红石灯一类的杂项任务，B站演示视频中有展示相关功能）

- 制造铁傀儡主任务运行演示
![alt text](doc/test.gif)

## 运行环境

### python 服务端
- Python 3.10

### Minecraft 游戏端
- Minecraft游戏本体 + computercraft模组 + 机械动力模组



## 运行
### 1. 运行 python 服务端
目前适配的是dify工作流调用形式，保留更多的模型端可编辑性，如果只是单纯的调用LLM，发送格式可能有变
进入server/chatflow.py，填入你自己dify工作流的API_key和URL


``` python
python server.py
```


### 2. 运行 Minecraft游戏端
启动安装有 computercraft模组 + 机械动力模组的Minecraft游戏本体，建议版本1.20.1，不确定其他版本电脑模组的API是否会发生更改
根据CC模组教程完成电脑的启动、标签和文件夹创建，再将client文件夹复制粘贴到对应的电脑文件夹中
搭建机械动力三自由度机械臂（略）
- 转速DEFAULT_RFP，机械臂完全收回时的起始位置START_POS 需要在config文件内配置
关于电脑红石端口设置和连线说明：（待完善）

直接在电脑终端窗口输入程序名，即可启动客户端
```lua
client
```

在界面进行问答操作，支持普通聊天、用自然语言控制开关灯和铁傀儡建造