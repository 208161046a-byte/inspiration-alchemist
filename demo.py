"""
灵感炼金士 - 快速演示脚本
展示系统的核心功能
"""
import requests
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

BASE_URL = "http://localhost:8000"


def print_section(title):
    """打印分隔线"""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)


def generate_narrative(core_concept):
    """生成叙事图谱"""
    print_section("开始创意孵化")
    print(f"核心意象: {core_concept}\n")

    # 调用API
    response = requests.post(
        f"{BASE_URL}/api/v1/creation/start",
        json={"core_concept": core_concept}
    )

    if response.status_code != 200:
        print(f"错误: {response.text}")
        return None

    task_id = response.json()["task_id"]
    print(f"任务ID: {task_id}")

    # 获取结果
    response = requests.get(f"{BASE_URL}/api/v1/creation/{task_id}/status")
    result = response.json()

    if not result.get("result"):
        print("错误: 未获取到结果")
        return None

    return result["result"]


def display_results(data):
    """显示生成结果"""
    graph = data["graph"]
    characters = data["characters"]
    conflicts = data["conflicts"]
    review = data["review"]

    print_section("叙事图谱概览")
    print(f"图谱ID: {graph['graph_id']}")
    print(f"节点数: {len(graph['nodes'])}")
    print(f"连接数: {len(graph['edges'])}")
    print(f"一致性评分: {graph['consistency_score']:.1%}")

    print_section("角色档案")
    for char in characters:
        print(f"\n[{char['role'].upper()}] {char['name']}")
        print(f"  MBTI: {char['mbti']}")
        print(f"  背景: {char['background'][:60]}...")
        print(f"  核心动机: {char['core_motivation']}")

    print_section("核心冲突")
    for i, conf in enumerate(conflicts, 1):
        intensity_bar = "█" * int(conf['intensity']) + "░" * (10 - int(conf['intensity']))
        print(f"\n{i}. [{intensity_bar}] {conf['intensity']}/10")
        print(f"   {conf['description']}")
        print(f"   选项A: {conf['stakes']['option_a']}")
        print(f"   选项B: {conf['stakes']['option_b']}")

    print_section("评审报告")
    print(f"发现问题: {review['issue_count']}个")
    print(f"严重程度分布:")
    for severity, count in review['severity_breakdown'].items():
        if count > 0:
            print(f"  - {severity}: {count}")
    print(f"\n整体一致性: {review['consistency_score']:.1%}")


def main():
    """主函数"""
    print("""
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║           灵感炼金士 - 多Agent创意孵化系统                  ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
    """)

    # 测试用例
    test_cases = [
        "废土上的最后一座图书馆",
        "赛博朋克寺庙中的AI僧侣",
        "时间旅行者的悖论咖啡馆"
    ]

    for i, concept in enumerate(test_cases, 1):
        print(f"\n{'#' * 70}")
        print(f"# 测试用例 {i}/3")
        print(f"{'#' * 70}")

        try:
            data = generate_narrative(concept)
            if data:
                display_results(data)
        except Exception as e:
            print(f"错误: {e}")

    print_section("演示完成")
    print("\n提示:")
    print("  - 访问 http://localhost:3000 查看交互式可视化界面")
    print("  - 访问 http://localhost:8000/docs 查看API文档")
    print("  - 运行 python demo.py 重新演示\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n演示中断")
        sys.exit(0)
