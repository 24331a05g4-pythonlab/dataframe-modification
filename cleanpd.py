import pandas as pd
data={'name':['Keerthi','Dhaanvi','Jaswitha'], 'age':[25, 30, 35]}
df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)
df.columns = df.columns.str.capitalize()
df.drop_duplicates(inplace=True)
df['Age'] = df['Age'].astype(int)
df['Salary'] = [50000, 60000, 70000]
df['Bonus'] = df['Salary'] * 0.10
df.loc[df['Age'] > 28, 'Bonus'] += 500
df.rename(columns={'Name': 'Employee_Name'}, inplace=True)
print("\nCleaned and Modified DataFrame:")
print(df)