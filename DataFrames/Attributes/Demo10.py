import pandas as pd
data={
    'Student':['Amit','John','Jocob','David','Steve'],
    'Rank':[1,4,3,5,2],
    'Marks':[95,70,80,60,90]
}
df=pd.DataFrame(data,index=['Row1','Row2','Row3','Row4','Row5'])
print('Student Record\n\n',df)
print("\nDataTypes:\n",df.dtypes)