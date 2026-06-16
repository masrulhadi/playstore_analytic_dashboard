import pandas as pd
import numpy as np
import os
from datetime import datetime

def ambil_dataset():
    # 1. Dapatkan folder tempat script ini berada (yaitu folder 'utils')
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 2. Naik satu level ke atas untuk mendapatkan folder utama ('playstore_analytic_dashboard')
    base_dir = os.path.dirname(current_dir)
    
    # 3. Gabungkan dengan folder 'data' dan nama filenya
    data_path = os.path.join(base_dir, "data", "apps_metadata.csv")
    
    return data_path
        
def ubah_satuan(val):
    if pd.isna(val) or val is None:
        return "0"
    
    val = float(val)
    if val >= 1_000_000_000:
        return f"{val / 1_000_000_000:.1f}B"
    elif val >= 1_000_000:
        return f"{val / 1_000_000:.1f}M"
    elif val >= 1_000:
        return f"{val / 1_000:.1f}K"
    else:
        return str(int(val))
    
def ubah_rating(rating):
    if pd.isna(rating) or rating is None:
        return "N/A"
    
    if rating >= 4.5:
        return "Excellent"
    elif rating >= 4.0:
        return "Very Good"
    elif rating >= 3.0:
        return "Good"
    elif rating >= 2.0:
        return "Average"
    else:
        return "Below Average"
    
def ubah_kategori_installs(installs):
    if pd.isna(installs) or installs is None:
        return "N/A"
    
    installs = float(installs)
    
    if installs >= 500_000_000:
        return "Mega"             # 500 Juta s.d. 5 Miliar+
    elif installs >= 100_000_000:
        return "Very Large"       # 100 Juta s.d. 499,9 Juta
    elif installs >= 10_000_000:
        return "Large"            # 10 Juta s.d. 99,9 Juta
    elif installs >= 1_000_000:
        return "Medium"           # 1 Juta s.d. 9,9 Juta
    else:
        return "Small"            # Di bawah 1 Juta
    
def ubah_kategori_size(size_mb):
    if pd.isna(size_mb) or size_mb is None:
        return "N/A"
    
    if size_mb >= 200.0:
        return "Large"
    elif size_mb >= 50.0:
        return "Medium"
    else:
        return "Small"
    
def process_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    
    rename_mapping = {
        'average_rating': 'rating',
        'has_in_app_purchases': 'in_app_purchases',
        'app_popularity_score': 'popularity_score'
    }
    df.rename(columns={k: v for k, v in rename_mapping.items() if k in df.columns}, inplace=True)
    
    df['app_id'] = df['app_id'].astype(str)
    df['app_name'] = df['app_name'].fillna('Unknown App').astype(str)
    df['developer_name'] = df['developer_name'].fillna('Unknown Developer').astype(str)
    df['category'] = df['category'].fillna('Unknown Category').astype(str)
    df['installs'] = pd.to_numeric(df['installs'], errors='coerce').fillna(0).astype(int)
    df['app_size_mb'] = pd.to_numeric(df['app_size_mb'], errors='coerce').fillna(0.0).astype(float)
    df['rating'] = pd.to_numeric(df['rating'], errors='coerce').fillna(0.0).astype(float)
    df['min_android_version'] = pd.to_numeric(df['min_android_version'], errors='coerce').fillna(4.0).astype(float)
    df['in_app_purchases'] = df['in_app_purchases'].astype(bool)
    df['editor_choice'] = df['editor_choice'].astype(bool)
    df['popularity_score'] = pd.to_numeric(df['popularity_score'], errors='coerce').fillna(0.0).astype(float)
    df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce')
    df['release_date'] = df['release_date'].fillna(pd.Timestamp('2020-01-01'))
    df['installs_formatted'] = df['installs'].apply(ubah_satuan)
    df['installs_bucket'] = df['installs'].apply(ubah_kategori_installs)
    df['app_size_category'] = df['app_size_mb'].apply(ubah_kategori_size)
    df['rating_bucket'] = df['rating'].apply(ubah_rating)
    df['review_sentiment'] = df['rating_bucket']
    
    reference_date = pd.Timestamp('2026-06-16')
    df['days_since_release'] = (reference_date - df['release_date']).dt.days
    df['days_since_release'] = df['days_since_release'].clip(lower=0)
    
    dev_counts = df['developer_name'].value_counts().to_dict()
    df['developer_app_count'] = df['developer_name'].map(dev_counts)
    
    df.sort_values(by=['installs', 'rating', 'popularity_score'], ascending=[False, False, False], inplace=True)
    df['overall_rank'] = np.arange(1, len(df) + 1)
    df['category_rank'] = df.groupby('category')['overall_rank'].rank(method='first', ascending=True).astype(int)
    df.sort_values(by='overall_rank', ascending=True, inplace=True)
    df.reset_index(drop=True, inplace=True)
    
    return df

def load_app_dataset() -> pd.DataFrame:
    filepath = ambil_dataset()
    if filepath is None:
        raise FileNotFoundError("Dataset tidak ditemukan!")
    
    df = pd.read_csv(filepath, low_memory=False)
    
    df_processed = process_data(df)
    return df_processed