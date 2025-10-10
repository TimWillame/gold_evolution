# src/preprocessing.py

import pandas as pd
import os

def load_csv(filepath, datetime_cols=['Date', 'Time']):
    """
    Charge un fichier CSV XAU/USD et convertit Date + Time en Datetime.
    
    Args:
        filepath (str): Chemin vers le CSV.
        datetime_cols (list): Colonnes à combiner pour créer Datetime.
    
    Returns:
        pd.DataFrame: DataFrame avec index Datetime et colonnes OHLCV.
    """
    df = pd.read_csv(filepath)
    
    # Combiner Date + Time en datetime
    df['Datetime'] = pd.to_datetime(df[datetime_cols[0]] + ' ' + df[datetime_cols[1]])
    df = df.set_index('Datetime')
    
    # Supprimer les colonnes originales
    df = df.drop(columns=datetime_cols)
    
    # Vérifier l’ordre chronologique
    df = df.sort_index()
    
    return df

def load_all_csv(data_dir):
    """
    Charge tous les fichiers CSV dans un dossier et retourne un dictionnaire de DataFrames.
    
    Args:
        data_dir (str): Chemin du dossier contenant les CSV.
    
    Returns:
        dict: {nom_fichier_simplifié : DataFrame}
    """
    data_frames = {}
    files = [f for f in os.listdir(data_dir) if f.endswith('.csv')]
    
    for file in files:
        path = os.path.join(data_dir, file)
        # nom sans extension
        name = os.path.splitext(file)[0]
        data_frames[name] = load_csv(path)
    
    return data_frames

def basic_stats(df):
    """
    Affiche des statistiques de base pour un DataFrame OHLCV.
    """
    print("Aperçu des 5 premières lignes :")
    print(df.head())
    print("\nInfos générales :")
    print(df.info())
    print("\nStatistiques descriptives :")
    print(df.describe())

def resample_df(df, rule='D'):
    """
    Resample le DataFrame OHLCV sur une nouvelle fréquence (ex: 'D' pour daily, 'W' pour weekly).
    
    Args:
        df (pd.DataFrame): DataFrame OHLCV.
        rule (str): Nouvelle fréquence Pandas.
    
    Returns:
        pd.DataFrame: DataFrame resamplé.
    """
    ohlcv_dict = {
        'Open': 'first',
        'High': 'max',
        'Low': 'min',
        'Close': 'last',
        'Volume': 'sum'
    }
    df_resampled = df.resample(rule).agg(ohlcv_dict).dropna()
    return df_resampled
