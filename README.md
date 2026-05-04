# 灵感炼金士 - 多Agent创意孵化系统

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.136-green.svg)
![React](https://img.shields.io/badge/React-18.2-61dafb.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

**一个专为独立游戏开发者与小说作者设计的AI辅助创作工具**

通过多Agent协作从单一核心意象生成高一致性的世界观与叙事蓝图

[快速开始](#快速开始) • [文档](QUICKSTART.md) • [示例](examples/wasteland_library.json) • [报告问题](../../issues)

</div>

---

## 🎯 核心特性

- **🧠 长链推理**: 将核心意象拆解为6个维度(时间线、势力、技术、社会、资源、冲突)进行系统化推演
- **🤖 多Agent协作**: 5个专业Agent各司其职
  - 🔮 世界观Agent: 基于物理/社会规则生成底层约束
  - 👤 人物Agent: 依据MBTI与大五人格模型推演角色决策
  - ⚔️ 矛盾Agent: 主动注入不可调和的两难困境
  - ✅ 评审Agent: 一致性校验与反事实追问
  - 🎭 主控Agent: 协调全局工作流
- **📊 交互式可视化**: D3.js力导向图展示叙事图谱,支持拖拽、缩放和冲突热力图
- **🔌 模拟LLM模式**: 开箱即用,无需API密钥,后续可无缝接入真实LLM

## 快速开始

### 环境要求

- Python 3.8+
- Node.js 16+
- npm 或 yarn

### 安装后端

```bash
# 安装Python依赖
pip install -r requirements.txt

# 启动后端服务
cd backend
python -m app.main
```

后端将在 `http://localhost:8000` 运行,API文档位于 `http://localhost:8000/docs`

### 安装前端

```bash
# 安装前端依赖
cd frontend
npm install

# 启动开发服务器
npm start
```

前端将在 `http://localhost:3000` 运行

### 使用示例

1. 打开浏览器访问 `http://localhost:3000`
2. 在输入框中输入核心意象,例如: "废土上的最后一座图书馆"
3. 点击"开始孵化"按钮
4. 等待系统生成叙事图谱
5. 在可视化界面中探索节点关系和冲突强度

## 项目结构

```
inspiration-alchemist/
├── backend/                # FastAPI后端
│   └── app/
│       ├── agents/        # Agent实现
│       │   ├── master_agent.py      # 主控Agent
│       │   ├── world_agent.py       # 世界观Agent
│       │   ├── character_agent.py   # 人物Agent
│       │   ├── conflict_agent.py    # 矛盾Agent
│       │   └── review_agent.py      # 评审Agent
│       ├── models/        # 数据模型
│       ├── api/           # API路由
│       ├── services/      # 服务层
│       └── core/          # 核心配置
├── frontend/              # React前端
│   └── src/
│       ├── components/    # React组件
│       │   └── GraphView.tsx  # 图谱可视化
│       └── hooks/         # 自定义Hooks
├── examples/              # 示例数据
└── templates/             # 模板文件
```

## API端点

### 创意生成
- `POST /api/v1/creation/start` - 开始新的创意孵化
- `GET /api/v1/creation/{task_id}/status` - 查询生成进度

### 叙事图谱
- `GET /api/v1/graph/{graph_id}` - 获取叙事图谱
- `POST /api/v1/graph/{graph_id}/branch` - 添加新分支
- `GET /api/v1/graph/{graph_id}/export?format=json` - 导出图谱

### 角色管理
- `GET /api/v1/characters/{character_id}` - 获取角色详情
- `POST /api/v1/characters/{character_id}/decision` - 记录角色决策

## 技术栈

**后端**:
- FastAPI - 高性能异步Web框架
- Pydantic - 数据验证与序列化
- SQLite - 轻量级数据库

**前端**:
- React 18 - UI框架
- TypeScript - 类型安全
- D3.js - 数据可视化

**AI层**:
- Mock LLM Service - 模拟推理引擎(可替换为OpenAI/Claude)

## 配置

创建 `.env` 文件(可选):

```env
# 服务器配置
BACKEND_PORT=8000
FRONTEND_PORT=3000

# AI模型配置(生产环境)
OPENAI_API_KEY=sk-xxx
CLAUDE_API_KEY=sk-xxx

# 模拟模式
MOCK_MODE=true
RESPONSE_DELAY_MS=500
```

## 开发指南

### 添加新的Agent

1. 在 `backend/app/agents/` 创建新的Agent类
2. 继承 `BaseAgent` 并实现 `process()` 方法
3. 在 `MasterAgent` 中注册新Agent

### 自定义冲突模板

编辑 `backend/app/agents/conflict_agent.py` 中的 `CONFLICT_TEMPLATES` 列表

### 扩展人格模型

修改 `backend/app/agents/character_agent.py` 中的 `STRESS_RESPONSES` 映射表

## 未来规划

- [ ] 接入真实LLM API (GPT-4, Claude 3)
- [ ] 多用户协作编辑
- [ ] AI辅助章节生成
- [ ] 版本控制与历史回溯
- [ ] 插件系统支持自定义Agent

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request!

---

**灵感炼金士** - 让每个创意都闪耀光芒 ✨
