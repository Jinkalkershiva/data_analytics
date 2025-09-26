import pandas as pd
data ={
    'Student':["Shiva","Rohan","YuvaRaj","ManiCharan","VedhanthGuptha"],
    'Roll':[1,2,3,4,5],
    'Marks':[95,96,95,98,91]
}
df=pd.DataFrame(data,index=['std1','std2','std3','std4','std5'])
print("Student Record \n\n",df)

print("\n value=\n",df.iloc[[1,2]])