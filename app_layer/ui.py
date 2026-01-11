#建立系统交互界面的命令行界面，现阶段只有5个功能：1，质量预测；2，数据可视化；3，服务注册；4，退出系统
import sys
sys.path.append(r'C:\Users\Administrator\Desktop\2.0')

def print_menu():
    print("====================================")
    print("欢迎使用imos,请选择功能:")
    print("1. 质量预测")
    print("2. 数据可视化")
    print("3. 模型注册")
    print("4. 故障诊断")
    print("5. 退出系统")
    print("====================================")
    choice = input("请输入选项(1-5): ")
    if choice in ['1', '2', '3', '4', '5']:
        return choice
    else:
        print("无效选项，请重新输入。")
        return None
    
def exist_system():
    print("感谢使用imos,再见!")
    sys.exit(0)

def service_register():
    register_table=input("请依次输入注册表信息：'model_type'、'scene'、'model_input_shape'、'model_path'、'output'： \n 示例输入：torch、predict_quality、(1,80008,3)、C:/Users/Administrator/Desktop/2.0/model_base/cnn.h5、roughness \n").split()
    user_input=['3',register_table]
    print(user_input)
    from calculate_layer.monitor import monitor_input
    res=monitor_input(user_input=user_input)
    print(res)
    return

def quality_predict():
    num=input("请输入需要进行质量预测的设备编号(如1)：")
    user_input=['1',num]
    from calculate_layer.monitor import monitor_input
    res=monitor_input(user_input=user_input)
    print(res)
    return

def fault_diagnosis():
    num=input("请输入需要进行故障诊断的设备编号(如1)：")
    user_input=['4',num]
    from calculate_layer.monitor import monitor_input
    res=monitor_input(user_input=user_input)
    print(res)
    return

def data_visualization():
    from calculate_layer.monitor import monitor_input
    monitor_input(user_input='2')
    return

if __name__ == "__main__":
    while True:
        #清理cmd显示
        # os.system('cls' if os.name == 'nt' else 'clear')
        choice = print_menu()
        if choice == '1':
            quality_predict()
        elif choice == '2':
            data_visualization()
        elif choice == '3':
            service_register()
        elif choice == '4':
            fault_diagnosis()
        elif choice == '5':
            exist_system()




































