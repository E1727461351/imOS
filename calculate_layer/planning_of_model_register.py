#对新模型做服务注册，将模型注册进模型库中并保存注册表



def start_model_register(user_input=None):
    import json
    import os
    if user_input is not None:
        # 获取config中的注册表文件位置
        print(user_input)
        try:
            from support_layer.get_config import get_config
            config = get_config('./config/config.ini')
            register_table = config.get('register_table', 'path')
        except Exception as e:
            return f'Error: {str(e)}'

        try:
            # 确保输入是包含5个元素的列表
            if len(user_input) != 5:
                return "Error: Input must contain exactly 5 elements: model_type, scene, input, model, output"

            # 创建新的注册表项
            new_entry = {
                'model_type': user_input[0],
                'scene': user_input[1],
                'input': user_input[2],
                'model': user_input[3],
                'output': user_input[4]
            }
            
            # 检查注册表文件是否存在
            if not os.path.exists(register_table):
                with open(register_table, 'w', encoding='utf-8') as f:
                    json.dump([new_entry], f, indent=4, ensure_ascii=False)
                return "New entry added successfully"
            
            # 读取现有注册表
            with open(register_table, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # 检查是否已存在相同记录
            for entry in data:
                if (entry['model_type'] == new_entry['model_type'] and
                    entry['scene'] == new_entry['scene'] and
                    entry['model'] == new_entry['model']):
                    return "Entry already exists"
            
            # 添加新记录并保存
            data.append(new_entry)
            with open(register_table, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            return "New entry added successfully"
        except Exception as e:
            return f'Error: {str(e)}'
    else:
        return "No input provided"



























