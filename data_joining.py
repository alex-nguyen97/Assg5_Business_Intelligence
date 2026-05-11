import pandas as pd

df = pd.read_excel('TransformedData/gamesv1.xlsx')
df2 = pd.read_excel('TransformedData/playersv1.xlsx')
df3 = pd.read_excel('TransformedData/statsv1.xlsx')

print(df.head())
print(df2.head())
print(df3.head())

# Merge the dataframes on the common key (e.g., 'game_id' or 'player_id')
merged_df = pd.merge(df, df3, on='GameId', how='inner')
merged_df = pd.merge(merged_df, df2, on='PlayerId', how='inner')

print(merged_df.head())

merged_df.to_excel('TransformedData/merged_data.xlsx', index=False)
