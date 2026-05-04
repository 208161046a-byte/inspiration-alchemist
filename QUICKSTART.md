# 灵感炼金士 - 快速开始指南

## 系统架构

```
┌─────────────────────────────────────────────────────┐
│                  前端 (React + D3.js)                │
│         http://localhost:3000                        │
│  ┌──────────────┐  ┌──────────┐  ┌──────────────┐  │
│  │  输入界面     │  │ 图谱可视化│  │ 角色面板      │  │
│  └──────────────┘  └──────────┘  └──────────────┘  │
└──────────────────────┬──────────────────────────────┘
                       │ REST API
┌──────────────────────▼──────────────────────────────┐
│              后端 (FastAPI)                          │
│         http://localhost:8000                        │
│  ┌──────────────────────────────────────────────┐  │
│  │           Master Agent (主控)                 │  │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  │  │
│  │  │ World    │  │Character │  │Conflict  │  │  │
│  │  │ Agent    │  │ Agent    │  │ Agent    │  │  │
│  │  └──────────┘  └──────────┘  └──────────┘  │  │
│  │  ┌──────────────────────────────────────┐  │  │
│  │  │       Review Agent (评审)             │  │  │
│  │  └──────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
```

## 安装步骤

### 1. 安装Python依赖

```bash
cd d:\mimo_test
pip install -r requirements.txt
```

### 2. 安装前端依赖

```bash
cd frontend
npm install
```

## 启动服务

### 方式一: 使用启动脚本(Windows)

**启动后端:**
```bash
start_backend.bat
```

**启动前端(新窗口):**
```bash
start_frontend.bat
```

### 方式二: 手动启动

**终端1 - 后端:**
```bash
cd d:\mimo_test
python -m uvicorn backend.app.main:app --reload
```

**终端2 - 前端:**
```bash
cd d:\mimo_test\frontend
npm start
```

## 使用系统

### 1. Web界面使用

1. 打开浏览器访问 `http://localhost:3000`
2. 在输入框中输入核心意象,例如:
   - "废土上的最后一座图书馆"
   - "赛博朋克寺庙中的AI僧侣"
   - "时间旅行者的悖论咖啡馆"
3. 点击"开始孵化"按钮
4. 等待生成完成(约2-5秒)
5. 在交互式图谱中:
   - **拖拽节点**: 鼠标左键拖动
   - **缩放**: 鼠标滚轮
   - **查看详情**: 悬停在节点上

### 2. API调用示例

```python
import requests

# 开始创意孵化
response = requests.post(
    "http://localhost:8000/api/v1/creation/start",
    json={"core_concept": "废土上的最后一座图书馆"}
)

task_id = response.json()["task_id"]

# 获取结果
result = requests.get(
    f"http://localhost:8000/api/v1/creation/{task_id}/status"
)

print(result.json())
```

### 3. 运行演示脚本

```bash
python demo.py
```

这将自动测试3个不同的核心意象并展示完整输出。

## 项目结构详解

```
inspiration-alchemist/
│
├── backend/                    # FastAPI后端
│   └── app/
│       ├── main.py            # 应用入口
│       │
│       ├── agents/            # Agent实现
│       │   ├── base_agent.py      # Agent基类
│       │   ├── master_agent.py    # 主控Agent - 协调工作流
│       │   ├── world_agent.py     # 世界观Agent - 生成环境约束
│       │   ├── character_agent.py # 人物Agent - MBTI人格建模
│       │   ├── conflict_agent.py  # 矛盾Agent - 生成两难困境
│       │   └── review_agent.py    # 评审Agent - 一致性校验
│       │
│       ├── models/            # Pydantic数据模型
│       │   ├── world.py           # 世界观模型
│       │   ├── character.py       # 角色模型
│       │   ├── conflict.py        # 冲突模型
│       │   └── narrative_graph.py # 叙事图谱模型
│       │
│       ├── services/          # 服务层
│       │   └── mock_llm.py        # 模拟LLM服务
│       │
│       ├── api/               # API路由
│       │   └── v1/
│       │       ├── endpoints/
│       │       │   ├── creation.py  # 创意生成接口
│       │       │   ├── graph.py     # 图谱查询接口
│       │       │   └── characters.py# 角色管理接口
│       │       └── __init__.py
│       │
│       └── core/              # 核心配置
│           └── config.py
│
├── frontend/                  # React前端
│   ├── public/
│   │   └── index.html
│   └── src/
│       ├── App.tsx            # 主应用组件
│       ├── App.css            # 应用样式
│       ├── index.tsx          # 入口文件
│       └── components/
│           ├── GraphView.tsx      # D3.js图谱可视化
│           └── GraphView.css
│
├── examples/                  # 示例数据
│   └── wasteland_library.json
│
├── templates/                 # 模板文件(预留)
│
├── demo.py                    # 演示脚本
├── test_final.py              # 测试脚本
├── start_backend.bat          # 后端启动脚本
├── start_frontend.bat         # 前端启动脚本
├── requirements.txt           # Python依赖
└── README.md                  # 项目文档
```

## 核心功能说明

### 1. 多Agent协作流程

```
用户输入核心意象
    ↓
Master Agent拆解任务
    ↓
┌─────────────────────────────────┐
│ 并行执行                         │
│  ├─ World Agent → 世界观框架     │
│  ├─ Character Agent × 4 → 角色  │
│  └─ Conflict Agent → 冲突网络    │
└─────────────────────────────────┘
    ↓
Review Agent一致性校验
    ↓
构建叙事图谱
    ↓
返回JSON结果
```

### 2. 数据结构

**叙事图谱 (NarrativeGraph)**
```json
{
  "graph_id": "graph_xxx",
  "core_concept": "废土上的最后一座图书馆",
  "nodes": [
    {
      "id": "node_xxx",
      "type": "character",
      "title": "艾琳·索恩",
      "content": {...},
      "metadata": {"role": "protagonist"}
    }
  ],
  "edges": [
    {
      "source": "node_a",
      "target": "node_b",
      "relationship": "influences",
      "weight": 0.8
    }
  ],
  "consistency_score": 0.9
}
```

### 3. 冲突强度可视化

- 🔴 红色 (8-10): 高张力道德困境
- 🟠 橙色 (6-7.9): 中度价值观冲突
- 🟡 黄色 (0-5.9): 轻度人际摩擦

## 自定义扩展

### 添加新的Agent

1. 创建 `backend/app/agents/my_agent.py`
2. 继承 `BaseAgent` 类
3. 实现 `async def process()` 方法
4. 在 `MasterAgent` 中注册

```python
from .base_agent import BaseAgent

class MyAgent(BaseAgent):
    async def process(self, input_data):
        # 你的逻辑
        return result
```

### 修改人格模型

编辑 `backend/app/agents/character_agent.py`:

```python
STRESS_RESPONSES = {
    "NEW_TYPE": "自定义压力反应描述",
    # ...
}
```

### 接入真实LLM

编辑 `backend/app/services/mock_llm.py`:

```python
async def generate_structured(self, prompt, system_prompt):
    if not settings.MOCK_MODE:
        # 调用OpenAI API
        response = await openai.ChatCompletion.acreate(...)
        return response.choices[0].message.content
```

## 常见问题

### Q: 后端启动失败?
A: 检查Python版本是否>=3.8,确保已安装所有依赖:
```bash
pip install -r requirements.txt
```

### Q: 前端无法连接后端?
A: 确认后端已在 `http://localhost:8000` 运行,检查浏览器控制台是否有CORS错误。

### Q: 图谱显示空白?
A: 检查浏览器控制台错误,确保D3.js已正确安装:
```bash
cd frontend
npm install d3 @types/d3
```

### Q: 如何导出图谱?
A: 目前支持JSON格式,访问:
```
GET /api/v1/graph/{graph_id}/export?format=json
```

## 性能优化建议

1. **节点数量**: 当前实现在100节点内流畅,超过需优化D3渲染
2. **并发请求**: FastAPI天然支持异步,可处理多个同时生成任务
3. **缓存**: 生产环境建议添加Redis缓存常用模板

## 下一步

- [ ] 探索Web界面,尝试不同的核心意象
- [ ] 阅读API文档: `http://localhost:8000/docs`
- [ ] 查看示例数据: `examples/wasteland_library.json`
- [ ] 修改Agent逻辑,定制生成规则
- [ ] 贡献代码或报告Issue

---

**祝你创作愉快!** ✨
