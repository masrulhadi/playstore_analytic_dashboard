import pandas as pd
import numpy as np
import os
from datetime import datetime

def ambil_data():
    # 1. Cari tahu di folder mana file script Python ini sedang dijalankan
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 2. Gabungkan dengan folder 'data' dan nama filenya
    data_path = os.path.join(base_dir, "data", "apps_metadata.csv")
    
    # 3. Cek apakah ada
    if os.path.exists(data_path):
        return data_path
        
    return None