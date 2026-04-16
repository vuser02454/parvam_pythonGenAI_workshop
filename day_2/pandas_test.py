import pandas as pd
df = pd.read_csv("train.txt", sep=";", names=["text", "emotion"])
print(df.tail()) #for the bottom 5 rows
print(df.head()) #for the top 5 rows
df = df.dropna() #to drop the rows with missing values
print(df.isnull().sum()) #to check for any remaining missing values

x =[1,2,3,4,5  ]
y = [i*2 for i in x]  # list comprehension to create a new list with elements multiplied by 2
print(y)  # Output: [2, 4   , 6, 8, 10] 
            