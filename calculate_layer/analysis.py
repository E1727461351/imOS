#分析输入类别，根据不同类别选取不同计划

def analysis_input(user_input):
    try:
        input_type=user_input[0]
        if input_type=='1':
            from .planning_of_predict import start_quality_predict
            res=start_quality_predict(user_input[1])
            return res
        
        elif input_type=='2':
            from .planning_of_jianmo import start_custom_live_server
            start_custom_live_server()
            return
        
        elif input_type=='3':
            from .planning_of_model_register import start_model_register
            res=start_model_register(user_input[1])
            return res

        elif input_type=='4':
            from .planning_of_diagnosis import start_fault_diagnosis
            res=start_fault_diagnosis(user_input[1])
            return res
    except:
        return












