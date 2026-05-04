import requests
import json
import sys

# 设置输出编码
sys.stdout.reconfigure(encoding='utf-8')

# 测试完整流程
base_url = "http://localhost:8000"

print("=" * 60)
print("Step 1: 开始创意孵化")
print("=" * 60)
url = f"{base_url}/api/v1/creation/start"
data = {"core_concept": "废土上的最后一座图书馆"}
response = requests.post(url, json=data)
result = response.json()
print(f"任务ID: {result['task_id']}")
print(f"状态: {result['status']}")

print("\n" + "=" * 60)
print("Step 2: 获取生成结果")
print("=" * 60)
task_id = result['task_id']
url = f"{base_url}/api/v1/creation/{task_id}/status"
response = requests.get(url)
full_result = response.json()

if full_result['result']:
    graph = full_result['result']['graph']
    print(f"\n图谱ID: {graph['graph_id']}")
    print(f"核心意象: {graph['core_concept']}")
    print(f"节点数: {len(graph['nodes'])}")
    print(f"边数: {len(graph['edges'])}")
    print(f"一致性评分: {graph['consistency_score']:.2%}")
    print(f"状态: {graph['status']}")

    # 显示节点类型分布
    node_types = {}
    for node in graph['nodes']:
        node_type = node['type']
        node_types[node_type] = node_types.get(node_type, 0) + 1

    print("\n节点类型分布:")
    for ntype, count in node_types.items():
        print(f"  - {ntype}: {count}")

    # 显示角色信息
    print("\n生成的角色:")
    characters = full_result['result']['characters']
    for char in characters:
        print(f"  - {char['name']} ({char['role']}, {char['mbti']})")

    # 显示冲突信息
    print("\n生成的冲突:")
    conflicts = full_result['result']['conflicts']
    for conf in conflicts:
        desc = conf['description'][:50] if len(conf['description']) > 50 else conf['description']
        print(f"  - [{conf['intensity']}/10] {desc}...")

    # 显示评审结果
    review = full_result['result']['review']
    print(f"\n评审结果:")
    print(f"  - 问题数: {review['issue_count']}")
    print(f"  - 一致性评分: {review['consistency_score']:.2%}")

    print("\n" + "=" * 60)
    print("SUCCESS: System is working correctly!")
    print("=" * 60)
else:
    print("ERROR: No result received")
