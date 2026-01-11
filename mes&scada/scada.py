from flask import Flask, jsonify
import json
import random

app = Flask(__name__)

@app.route('/api/scada', methods=['GET'])
def get_json_data():
    with open('scada.json', 'r', encoding='utf-8') as json_file:
        json_data = json.load(json_file)
    
    # 遍历 json 数据，修改 fieldType 字段
    for node in json_data:
        node_type = node.get('edge-node') or node.get('end-node')
        if node_type and 'equipmentDataFields' in node_type:
            for field in node_type['equipmentDataFields']:
                if 'fieldType' in field:
                    field['fieldType'] = random.uniform(40, 50)
    
    return jsonify(json_data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002, debug=True)
