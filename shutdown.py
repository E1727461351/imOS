import paho.mqtt.client as mqtt
import json

def get_key_by_value(mac_dict_str, value):
    try:
        import ast
        # 解析 mac_dict 字符串为字典
        mac_dict = ast.literal_eval(mac_dict_str) if isinstance(mac_dict_str, str) else mac_dict_str
        if not isinstance(mac_dict, dict):
            return f"Error: mac_dict must be a dict, got {type(mac_dict)}"
        
        # 尝试将 value 转换为整数（如果 mac_dict 的值是整数）
        try:
            value = int(value)
        except (ValueError, TypeError):
            pass  # 如果无法转换，保留原始 value

        # 根据值查找键
        for key, val in mac_dict.items():
            if val == value:
                return key
        return f"Error: No key found for value {value}"
    
    except Exception as e:
        return f"Error: {str(e)}"


def send_plc_data(input_type,device_num,msg):
    try:
        from support_layer.get_config import get_config
        config = get_config('./config/config.ini')
        BROKER = config.get('MQTT', 'BROKER')
        PORT = int(config.get('MQTT', 'PORT'))  # 确保端口是整数
        TOPIC = config.get('MQTT', 'TOPIC_CLOUD')
        mac_dict = config.get('mac_dict', 'dict')
        mac = get_key_by_value(mac_dict,device_num)
        print(f"MAC: {mac}")
        if input_type=='msg':
            msg_type='reverse_plc'
        else:
            msg_type='shutdown'
        message = {
            'end_num': device_num,
            'mac': mac,
            # 'type': 'reverse_plc',
            'type': msg_type,
            'plc_data': msg
        }
        message = json.dumps(message, ensure_ascii=False)

        # 设置连接回调
        def on_connect(client, userdata, flags, rc):
            print(f"Connected with result code {rc}")
            if rc != 0:
                print(f"Connection failed: {mqtt.connack_string(rc)}")

        client = mqtt.Client()
        client.on_connect = on_connect
        client.connect(BROKER, PORT, 60)
        client.loop_start()
        
        # 发布消息并检查结果
        result = client.publish(TOPIC, message)
        if result.rc == mqtt.MQTT_ERR_SUCCESS:
            print("Message published successfully")
        else:
            print(f"Publish failed: {mqtt.error_string(result.rc)}")
        
        client.loop_stop()
        client.disconnect()
        return "Message sent"

    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == "__main__":
    input_type=input("Enter type (msg/shutdown): ")
    if input_type == 'msg':
        dev=input("Enter device number and plc message (e.g. : 1,12-35-17-42): ")
        dev,msg=dev.replace(" ","").split(",")
        response = send_plc_data(input_type,dev,msg)
        print("sucessfully sent shutdown command:", response)
    else:
        dev=input("Enter device number (e.g. : 1): ")
        response = send_plc_data(input_type,dev,'000')
        print("sucessfully sent shutdown command:", response)  
    #输入为，或空格分隔
    




