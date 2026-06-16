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