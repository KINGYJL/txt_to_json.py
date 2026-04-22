import json

def txt_to_json(txt_file, json_file):
    # 读取 OISD 规则
    with open(txt_file, 'r') as f:
        lines = f.readlines()

    # 提取域名规则
    rules = []
    for line in lines:
        line = line.strip()
        if line and line.startswith('||'):
            rules.append(line[2:])  # 去掉 '||'

    # 创建 JSON 数据结构
    json_data = {
        "rules": rules
    }

    # 将数据写入 JSON 文件
    with open(json_file, 'w') as f:
        json.dump(json_data, f, indent=4)

    print(f"转换完成，JSON 文件保存为 {json_file}")

# 使用示例
txt_to_json('oisd_rules.txt', 'oisd_rules.json')