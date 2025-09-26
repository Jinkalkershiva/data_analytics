import pandas as pd
data= {
    "Student":["Shiv",'Rudra','Mahadev','Nilakanta'],
    'palce':['Ujjain','Nageshwar','ShreeKalaHasthiswar','Kailasa'],
    'Number':[1,2,3,4]
}
df=pd.DataFrame(data,index=['RowA','RowB','RowC','RowD'] )
print("Temple Records\n\n",df)
print("\nNumber of Dimentions:\n",df.shape)
print("\nNumber of index:\n",df.index)