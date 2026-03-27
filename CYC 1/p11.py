import pandas as pd
data={'students':['alice','bob','charlie','peter','franco','abin','sony','vinu'],
      'marks':[85,78,92,88,90,75,80,85],
      'class':['a','a','b','b','a','b','a','b'],
      'subject':['math','math','math','math','sci','sci','sci','sci']}
df=pd.DataFrame(data)
print("ORIGINAL DATA:")
print(df)

pivot_table=pd.pivot_table(df,values='marks',index='class',columns='subject',aggfunc='mean')
print("pivot table(average mrks per class and sub is):")
print(pivot_table)

cross_tab=pd.crosstab(df['class'],df['subject'])
print(cross_tab)