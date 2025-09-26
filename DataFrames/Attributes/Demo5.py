#Iterate pandas DataFrame
#Code B Shiva
import pandas as pd
data={
    "Student":["Shiva","Rohan","ManiCharan","saiKumar","shivaSai"],
    "Rank":[1,4,5,6,7],
    "Marks":[99,98,97,96,94]
}
df=pd.DataFrame(data,index=['st1','st2','st3','st4','st5'])
print("Student Records\n\n",df)

print('\n\nDisplaying the columns:')
for col in df:
    print(col)