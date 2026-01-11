###calling the different models for the program




class CallingModel:
    def __init__(self, model):
        self.model = model

    def call_model(self, input_data):
        return self.model.process(input_data)
    

































