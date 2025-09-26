import pandas as pd
data1={
    'Id':['s1','s2','s3','s4','s5'],
    'Student':['shiva','sai','shubham','suhas','srujan'],
    'Roll':[11,12,13,14,15]
}
data2={
    'Id':['s6','s7','s8'],
    'Student':['Prasad','Vikas','Nikhil'],
    'Roll':[16,17,18]
}
#DataFrame
dataFrame1 =pd.DataFrame(data1,index=["Student1","Student2","Student3","Studen4","Studen5"])
print("DtaFrame1=\n",dataFrame1)
dataFrame2=pd.DataFrame(data2,index=["Student6","Student7","Student8"])
print("\nDataFrame2=\n",dataFrame2)

#Concatinate two DataFrame
resDF= pd.concat([dataFrame1,dataFrame2])
print("\nConcatenating DataFrame:\n",resDF)
