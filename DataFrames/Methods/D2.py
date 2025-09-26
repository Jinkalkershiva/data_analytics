import pandas as pd
data= {
    "Student":["Shiv",'Rudra','Mahadev','Nilakanta','Jai','yogeshwar'],
    'palce':['Ujjain','Nageshwar','ShreeKalaHasthiswar','Kailasa','jaipur','yogh'],
    'Number':[1,2,3,4,5,6]
}
df=pd.DataFrame(data,index=['RowA','RowB','RowC','RowD','RowE','RowF'])
print("Temple Records\n\n",df)

#Return the last n rows
print("\nLast 2 rows\n",df.tail(2))
print("\nLast 5 rows\n",df.tail())

