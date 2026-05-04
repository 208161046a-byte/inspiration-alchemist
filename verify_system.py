"""
系统完整性验证脚本
检查所有必需组件是否就绪
"""
import os
import sys
from pathlib import Path

def check_file(path, description):
    """检查文件是否存在"""
    exists = os.path.exists(path)
    status = "[OK]" if exists else "[FAIL]"
    print(f"  {status} {description}: {path}")
    return exists

def check_directory(path, description):
    """检查目录是否存在"""
    exists = os.path.isdir(path)
    status = "[OK]" if exists else "[FAIL]"
    print(f"  {status} {description}: {path}")
    return exists

def main():
    print("=" * 70)
    print("  灵感炼金士 - 系统完整性检查")
    print("=" * 70)

    base_dir = Path(__file__).parent
    all_passed = True

    # 1. 检查后端核心文件
    print("\n[1] 后端核心文件")
    backend_files = [
        ("backend/app/main.py", "应用入口"),
        ("backend/app/agents/master_agent.py", "主控Agent"),
        ("backend/app/agents/world_agent.py", "世界观Agent"),
        ("backend/app/agents/character_agent.py", "人物Agent"),
        ("backend/app/agents/conflict_agent.py", "矛盾Agent"),
        ("backend/app/agents/review_agent.py", "评审Agent"),
        ("backend/app/services/mock_llm.py", "模拟LLM服务"),
        ("backend/app/models/narrative_graph.py", "叙事图谱模型"),
    ]
    for path, desc in backend_files:
        if not check_file(base_dir / path, desc):
            all_passed = False

    # 2. 检查API端点
    print("\n[2] API路由")
    api_files = [
        ("backend/app/api/v1/endpoints/creation.py", "创意生成接口"),
        ("backend/app/api/v1/endpoints/graph.py", "图谱查询接口"),
        ("backend/app/api/v1/endpoints/characters.py", "角色管理接口"),
    ]
    for path, desc in api_files:
        if not check_file(base_dir / path, desc):
            all_passed = False

    # 3. 检查前端文件
    print("\n[3] 前端文件")
    frontend_files = [
        ("frontend/package.json", "前端依赖配置"),
        ("frontend/src/App.tsx", "主应用组件"),
        ("frontend/src/components/GraphView.tsx", "图谱可视化组件"),
        ("frontend/public/index.html", "HTML模板"),
    ]
    for path, desc in frontend_files:
        if not check_file(base_dir / path, desc):
            all_passed = False

    # 4. 检查配置文件
    print("\n[4] 配置文件")
    config_files = [
        ("requirements.txt", "Python依赖"),
        (".env", "环境变量(可选)"),
    ]
    for path, desc in config_files:
        exists = check_file(base_dir / path, desc)
        if path == ".env":
            # .env是可选的
            pass
        elif not exists:
            all_passed = False

    # 5. 检查文档
    print("\n[5] 文档")
    doc_files = [
        ("README.md", "项目说明"),
        ("QUICKSTART.md", "快速开始指南"),
        ("PROJECT_SUMMARY.md", "项目总结"),
    ]
    for path, desc in doc_files:
        check_file(base_dir / path, desc)

    # 6. 检查示例数据
    print("\n[6] 示例数据")
    example_files = [
        ("examples/wasteland_library.json", "废土图书馆示例"),
    ]
    for path, desc in example_files:
        check_file(base_dir / path, desc)

    # 7. 检查依赖
    print("\n[7] Python依赖")
    try:
        import fastapi
        print(f"  [OK] FastAPI: {fastapi.__version__}")
    except ImportError:
        print("  [FAIL] FastAPI: 未安装")
        all_passed = False

    try:
        import pydantic
        print(f"  [OK] Pydantic: {pydantic.__version__}")
    except ImportError:
        print("  [FAIL] Pydantic: 未安装")
        all_passed = False

    try:
        import uvicorn
        print(f"  [OK] Uvicorn: {uvicorn.__version__}")
    except ImportError:
        print("  [FAIL] Uvicorn: 未安装")
        all_passed = False

    # 8. 检查Node.js
    print("\n[8] Node.js环境")
    import subprocess
    try:
        result = subprocess.run(["node", "--version"], capture_output=True, text=True, timeout=5)
        print(f"  [OK] Node.js: {result.stdout.strip()}")
    except:
        print("  [FAIL] Node.js: 未找到")
        all_passed = False

    # npm检查(可选,因为前端依赖已安装)
    try:
        node_modules = base_dir / "frontend" / "node_modules"
        if node_modules.exists():
            print(f"  [OK] npm packages: 已安装 ({len(list(node_modules.iterdir()))} packages)")
        else:
            print(f"  [WARN] npm packages: 未安装 (运行 cd frontend && npm install)")
    except:
        pass

    # 总结
    print("\n" + "=" * 70)
    if all_passed:
        print("  [OK] 所有检查通过! 系统已就绪。")
        print("\n  下一步:")
        print("    1. 启动后端: python -m uvicorn backend.app.main:app --reload")
        print("    2. 启动前端: cd frontend && npm start")
        print("    3. 运行演示: python demo.py")
    else:
        print("  [FAIL] 部分检查失败,请查看上方输出并修复。")
    print("=" * 70)

    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
