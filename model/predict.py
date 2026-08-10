import pickle
import pandas as pd
MODEL_VERSION="1.0.0"

# import the ml model
with open('model/model.pkl', 'rb') as f:
    model = pickle.load(f)

def predict_output(input:dict):
    input_df=pd.DataFrame([input])

    output=model.predict(input_df)[0]
    return output
