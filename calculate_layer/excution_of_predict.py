#处理结果数据



def process_result(pred=None):
    if pred is not None:
        res='Roughness: '+str(pred[0][0] if pred.shape == (1, 1) else pred[0])
        return res
    else:
        return 'predict false,check the code..'


