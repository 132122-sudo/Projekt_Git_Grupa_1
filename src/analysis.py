#Działamy już z wczytanym plikiem csv
import pandas as pd

def analyze(records, criterion, filters=None):
    """Zwróć tabelę raportu dla podanego kryterium i filtrów."""
    df = pd.DataFrame(records)
    df = df[df['OBJECT_NAME'].str.contains(criterion, case=False)]
    try:
        for column, value in filters.items():
            value = str(value)
            df = df[df[column].str.contains(value, case=False)]
        return df[['NORAD_CAT_ID', 'OBJECT_NAME' ,'OBJECT_TYPE']]
    except AttributeError:
        return df[['NORAD_CAT_ID', 'OBJECT_NAME' ,'OBJECT_TYPE']]

def summarize(records, criterion, filters=None):
    """Zwróć podsumowanie dla podanego kryterium i filtrów."""
    df = pd.DataFrame(records)
    df['COUNT'] = [1 for i in range(len(df))]
    df = df[df['OBJECT_NAME'].str.contains(criterion, case=False)]
    try:
        for column, value in filters.items():
            value = str(value)
            df = df[df[column].str.contains(value, case=False)]
        df = df[['OBJECT_TYPE', 'COUNT']].groupby(['OBJECT_TYPE']).count()
        return df.reset_index()
    except AttributeError:
        df = df[['OBJECT_TYPE', 'COUNT']].groupby(['OBJECT_TYPE']).count()
        return df.reset_index()
