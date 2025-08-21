import pickle
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from flask import Flask ,request,jsonify,render_template
'''It creates an instance of Flask class,
which will be your WSGI(Web Server Gateway Interface) application'''
application= Flask(__name__)
app=application

## import ridge regressor and standard scaler pickle
ridge_model= pickle.load(open(r'C:\Virtual Environment\venv\Extra_classes\Flask_Framework\models\ridgecv.pkl','rb'))
standard_scaler= pickle.load(open(r'C:\Virtual Environment\venv\Extra_classes\Flask_Framework\models\scaler.pkl','rb'))
@app.route("/") #home page
def index():
    return render_template('index.html')
@app.route('/predictdata',methods=['GET','POST']) #search is GET request and POST is query request
def predict_datapoint():
    if request.method== 'POST':
        #get all the input values from home.html
        Temperature= float(request.form.get('Temperature'))
        RH= float(request.form.get('RH'))
        Ws= float(request.form.get('Ws'))
        Rain= float(request.form.get('Rain'))
        FFMC= float(request.form.get('FFMC'))
        DMC= float(request.form.get('DMC'))
        ISI= float(request.form.get('ISI'))
        Classes= float(request.form.get('Classes'))
        Region= float(request.form.get('Region'))
        scaled_input= standard_scaler.transform([[Temperature,RH,Ws,Rain,FFMC,DMC,ISI,Classes,Region]])
        result= ridge_model.predict(scaled_input)
        return render_template('home.html',results=result[0])
    else:
        return render_template('home.html')
if __name__== "__main__":
    app.run(host="0.0.0.0") #our prog getting mapped to local IP address