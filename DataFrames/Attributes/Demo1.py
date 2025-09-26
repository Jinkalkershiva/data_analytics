#create a panda DF
# code by shiva
import pandas as pd
data ={
    'Student':["Shiva","Rohan","YuvaRaj","ManiCharan","VedhanthGuptha"],
    'Roll':[1,2,3,4,5],
    'Marks':[95,96,95,98,91]
}
df=pd.DataFrame(data)
print("Student Records\n\n",df)