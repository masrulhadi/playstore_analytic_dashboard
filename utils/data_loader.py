import pandas as pd
import numpy as np
import os
from datetime import datetime

def ambil_dataset():
    # 1. Cari tahu di folder mana file script Python ini sedang dijalankan
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 2. Gabungkan dengan folder 'data' dan nama filenya
    data_path = os.path.join(base_dir, "data", "apps_metadata.csv")
    
    # 3. Cek apakah ada
    if os.path.exists(data_path):
        return data_path
        
    return None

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