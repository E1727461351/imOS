#质量预测的planning，主要流程：
#1.从数据库提取指定设备上传的最后一组完整传感器数据
#2.合并8条数据，做解码得到完整的（80008，3）的原始数据
#3.做中值滤波模拟特征提取
#4.使用服务发现机制从模型库寻找合适的计算模型
#5.计算，获取结果并交给excution处理

import json
import os

def find_model(model_type, scene, data_type):#服务发现
    try:
        # 获取注册表路径
        from support_layer.get_config import get_config
        config = get_config('./config/config.ini')
        register_table = config.get('register_table', 'path').strip("'\"")
        
        # 验证注册表文件存在
        if not os.path.exists(register_table):
            return "Error: Register table file does not exist"
        
        # 读取注册表
        with open(register_table, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # 查找匹配的模型
        for entry in data:
            if (entry['model_type'] == model_type and 
                entry['scene'] == scene and 
                entry['input'] == str(data_type)):
                return entry['model']
        
        return "Error: No matching model found"
    
    except Exception as e:
        return f"Error: {str(e)}"




def start_quality_predict(device_num=None):#该输入应为用户通过UI输入的设备编号，如1
    if device_num!=None:
        #获取原始数据
        from data_manage_layer.database_operate import DatabaseOperate
        db=DatabaseOperate()
        table_name='end'+device_num+'_sensor'
        sensor_data=db.find_latest_complete_group(table_name)
        db.close()
        # print(len(sensor_data))
        #合并数据
        data_str=''
        for s in sensor_data:
            data_str+=s[-1]
        # print(data_str[0:100])
        #解压缩得到（1，80008，3）的数组
        from support_layer.data_decryption import decode_and_decompress
        raw_data=decode_and_decompress(data_str)
        print(raw_data.shape)
        #服务发现找合适的计算模型
        try:
            #模拟特征提取
            from scipy.signal import medfilt
            denoised_data = medfilt(raw_data, kernel_size=( 1,3,1))  # 对每个通道进行中值滤波模拟特征提取
            model_file=find_model(model_type='tensorflow',scene='predict_quality',data_type='(1,80008,3)')
            print(model_file)
            #做计算，得到结果
            import tensorflow as tf
            import numpy as np
            from sklearn.preprocessing import StandardScaler
            class RSquare(tf.keras.metrics.Metric):
                """自定义R方（决定系数）指标，用于回归模型评估。
                计算公式为：R² = 1 - (SSE / SST)，其中 SSE 是残差平方和，SST 是总平方和。
                """
                def __init__(self, name='r_square', **kwargs):
                    super().__init__(name=name, **kwargs)
                    self.sse = self.add_weight(name='sse', initializer='zeros')
                    self.sst = self.add_weight(name='sst', initializer='zeros')

                def update_state(self, y_true, y_pred, sample_weight=None):
                    y_true = tf.cast(y_true, self.dtype)
                    y_pred = tf.cast(y_pred, self.dtype)
                    self.sse.assign_add(tf.reduce_sum(tf.square(y_true - y_pred)))
                    self.sst.assign_add(tf.reduce_sum(tf.square(y_true - tf.reduce_mean(y_true))))

                def result(self):
                    return 1 - (self.sse / (self.sst + tf.keras.backend.epsilon()))

                def reset_states(self):
                    self.sse.assign(0.0)
                    self.sst.assign(0.0)
            def preprocess_single_sample(data, scaler=None):
                """对单个样本 (1, 80008, 3) 进行标准化"""
                if scaler is None:
                    scaler = StandardScaler()
                    data_scaled = scaler.fit_transform(data.reshape(-1, data.shape[-1])).reshape(data.shape)
                else:
                    data_scaled = scaler.transform(data.reshape(-1, data.shape[-1])).reshape(data.shape)
                return data_scaled
            saved_model = tf.keras.models.load_model(
            model_file,
            custom_objects={'RSquare': RSquare},  # 注意：传递类而非实例
            compile=False)
            #使用CPU
            os.environ["CUDA_VISIBLE_DEVICES"] = "-1"
            scaler = StandardScaler()
            scaler.fit(denoised_data[0])
            data_scaled = preprocess_single_sample(denoised_data, scaler)
            pred = saved_model.predict(data_scaled, verbose=0)
            #进行结果处理
            from calculate_layer.excution_of_predict import process_result
            res=process_result(pred)
            return res
        except Exception as e:
            return f'Error: {str(e)}'
    else:
        return
