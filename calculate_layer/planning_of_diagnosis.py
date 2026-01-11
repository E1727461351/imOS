#故障诊断





import json

def calculate_average(mes_data, scada_data):
    try:
        # 验证输入是字符串
        if not isinstance(mes_data, str):
            return f"Error: mes_data must be a string, got {type(mes_data)}"
        if not isinstance(scada_data, str):
            return f"Error: scada_data must be a string, got {type(scada_data)}"

        # 解析 JSON 字符串
        try:
            mes_dict = json.loads(mes_data) if mes_data else {}
        except json.JSONDecodeError:
            return "Error: Failed to parse mes_data JSON"
        
        try:
            scada_json = json.loads(scada_data) if scada_data else {}
        except json.JSONDecodeError:
            return "Error: Failed to parse scada_data JSON"

        # 验证 mes_dict 是字典
        if not isinstance(mes_dict, dict):
            return f"Error: Parsed mes_data must be a dict, got {type(mes_dict)}"
        
        # 将 scada_json 转换为列表（单一字典或列表均可处理）
        scada_list = [scada_json] if isinstance(scada_json, dict) else scada_json
        if not isinstance(scada_list, list):
            return f"Error: Parsed scada_data must be a dict or list, got {type(scada_json)}"

        # 提取 mes 数据中的数值
        mes_values = []
        quality_data = mes_dict.get("qualityDataFields", [])
        if not isinstance(quality_data, list):
            return f"Error: qualityDataFields must be a list, got {type(quality_data)}"
        
        for item in quality_data:
            if not isinstance(item, dict):
                continue
            if "upperSectionSize" in item:
                value = item["upperSectionSize"]
                if isinstance(value, (int, float, str)):
                    mes_values.append(float(value))
            if "taperSize" in item:
                value = item["taperSize"]
                if isinstance(value, (int, float, str)):
                    mes_values.append(float(value))

        # 提取 scada 数据中的数值
        scada_values = []
        for data in scada_list:
            if not isinstance(data, dict):
                continue
            equipment_data = data.get("edge-node", {}).get("equipmentDataFields", []) or \
                            data.get("end-node", {}).get("equipmentDataFields", [])
            if not isinstance(equipment_data, list):
                continue
            for item in equipment_data:
                if not isinstance(item, dict):
                    continue
                if "rapidTraverse" in item:
                    value = item["rapidTraverse"]
                    if isinstance(value, (int, float, str)):
                        scada_values.append(float(value))
                if "roughRetractAmount" in item:
                    value = item["roughRetractAmount"]
                    if isinstance(value, (int, float, str)):
                        scada_values.append(float(value))

        # 合并所有数值
        all_values = mes_values + scada_values

        # 检查是否有有效数据
        if not all_values:
            return "Error: No valid numerical data found"

        # 计算平均值
        average = sum(all_values) / len(all_values)
        return average

    except Exception as e:
        return f"Error: {str(e)}"



def start_fault_diagnosis(device_num=None):#该输入应为用户通过UI输入的设备编号，如1
    if device_num!=None:
        try:
        #获取原始数据
            from data_manage_layer.database_operate import DatabaseOperate
            db=DatabaseOperate()
            mes_table_name='end'+device_num+'_mes'
            scada_table_name='end'+device_num+'_scada'
            mes_data=db.get_last_record(mes_table_name)[-1]
            scada_data=db.get_last_record(scada_table_name)[-1]
            db.close()
            res=calculate_average(mes_data=mes_data,scada_data=scada_data)
            from calculate_layer.excution_of_diagnosis import process_result
            res=process_result(res,device_num)
            return res
        except Exception as e:
            return f"Error: {str(e)}"
    else:
        return