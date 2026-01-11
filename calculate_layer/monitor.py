#监听输入类型，并将监听到的数据传递至下一步进行分析,每个MAPE应为独立的进程

def monitor_input(user_input=None):
    if user_input!=None:
        #单开进程运行
        from .analysis import analysis_input
        res=analysis_input(user_input)
        return res
    else:
        return 'input is none,give the right input'























