import pandas as pd
data1 = {
    'Id':["S01","S02","S03","S04","S05","S06","S07"],
    'Student':["Karthi","Shiva","AlluArjun","RamCharan","ArjunReddy","Prabas","Rolex"],
    'Roll':[101,102,103,104,105,106,107]
}
data2 ={
    'Rank' :[1,4,3,5,2,6,7],
    'Marks': [95,70,80,60,90,50,30]
}
#DataFrames
dataFrame1=pd.DataFrame(data1)
print("\nDataFrame 1:\n",dataFrame1)
dataFrame2=pd.DataFrame(data2)
print("\nDataFrame 2:\n",dataFrame2)

#join Two DataFrames
Res_DataFrame= dataFrame1.join(dataFrame2)
print("\nJoining 2 Data Frames:\n",Res_DataFrame)

