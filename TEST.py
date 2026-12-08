##'voltage'
## 'current'
## 'temp'
## 'humidity'
## 'Ac_voltage'




## 'weekend'   y\n 
## 'holiday'   y\n
## 'hourOfDay' 1-24

## 'T2M_toc'



## 'DEMAND'


import pickle 
ran_for=pickle.load(open('reg.pkl','rb'))


out=ran_for.predict([[6.723642111,0.500896585,29.42340328,64,105.5924454,1,0,6,24.83019409]])[0]

print(out)


