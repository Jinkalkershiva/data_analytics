import pandas as pd
data= {
    "Student":["Shiv",'Rudra','Mahadev','Nilakanta','Jai','yogeshwar'],
    'palce':['Ujjain','Nageshwar','ShreeKalaHasthiswar','Kailasa','jaipur','yogh'],
    'Number':[1,2,3,4,5,6]
}
df=pd.DataFrame(data,index=['RowA','RowB','RowC','RowD','RowE','RowF'])
print("Temple Records\n\n",df)
print("\nFirst 2 Rows:\n",df.head(2))
print("\nFirst 1 Rows:\n",df.head(1))
print("\nFirst 5 Rows:\n",df.head())