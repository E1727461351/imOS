from flask import Flask, jsonify
from werkzeug.middleware.dispatcher import DispatcherMiddleware
import json
import random

# 第一个 Flask 应用
app_scada = Flask('scada')

@app_scada.route('/api/scada', methods=['GET'])
def get_scada_data():
    try:
        with open('scada.json', 'r', encoding='utf-8') as json_file:
            json_data = json.load(json_file)
    except FileNotFoundError:
        return jsonify({"error": "scada.json 文件未找到"}), 404
    except json.JSONDecodeError:
        return jsonify({"error": "scada.json 文件内容无效"}), 400

    for node in json_data:
        node_type = node.get('edge-node') or node.get('end-node')
        if node_type and 'equipmentDataFields' in node_type:
            for field in node_type['equipmentDataFields']:
                for key in field:
                    # 假设所有字段都需要被随机修改为40到50之间的浮点数
                    field[key] = round(random.uniform(40, 50), 2)

    return jsonify(json_data)

# 第二个 Flask 应用
app_mes = Flask('mes')

@app_mes.route('/api/mes', methods=['GET'])
def get_mes_data():
    try:
        with open('mes.json', 'r', encoding='utf-8') as json_file:
            json_data = json.load(json_file)
    except FileNotFoundError:
        return jsonify({"error": "mes.json 文件未找到"}), 404
    except json.JSONDecodeError:
        return jsonify({"error": "mes.json 文件内容无效"}), 400

    for node in json_data:
        if 'qualityDataFields' in node:
            for field in node['qualityDataFields']:
                for key in field:
                    # 假设所有字段都需要被随机修改为40到50之间的浮点数
                    field[key] = round(random.uniform(40, 50), 2)

    return jsonify(json_data)

# 创建主应用，结合 DispatcherMiddleware
app = Flask(__name__)

# 合并两个应用
app.wsgi_app = DispatcherMiddleware(app_scada.wsgi_app, {
    '/mes': app_mes
})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
