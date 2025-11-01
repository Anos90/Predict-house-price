import numpy as np
import pickle as pkl
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import OrdinalEncoder
def change(data):
    with open("forest.pkl","rb") as f:
        forest = pkl.load(f) 
    with open("ord_enc.pkl","rb") as f:
        ord_enc = pkl.load(f) 
    dic =  {k:i for i,k in enumerate(ord_enc.categories_[0])}
    data["ocean_proximity"] = dic[data.values[-1]]
    return forest.predict(data.values.reshape(1,-1))
values = [np.float64(-118.24), np.float64(34.13), np.int64(45),
       np.int64(1971), np.float64(439.0), np.int64(1245), np.int64(430),
       np.float64(4.0272), '1H Ocean']
change(values)