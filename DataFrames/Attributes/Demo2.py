import pandas as pd
data ={
    'Student':["Shiva","Rohan","YuvaRaj","ManiCharan","VedhanthGuptha"],
    'Roll':[1,2,3,4,5],
    'Marks':[95,96,95,98,91]
}
df=pd.DataFrame(data,index=['rowA','rowB','rowC','rowD','rowE'])
print("Student Record \n\n",df)
print("\nValue=",df.loc['rowA','Student'])