def generate_recomendation(df):
    res=[]
    if df['data_mb'].mean()>20:
        res.append('consider using low mb downloaded apps')
    if df['data_mb'].max()>90:
        res.append('Please delete some additional apps from your device')
    return res
        