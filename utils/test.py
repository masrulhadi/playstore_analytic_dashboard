import data_loader # Mengimport file kodemu

def buktikan_kode():
    print("🔄 Sedang mencoba memuat dataset...")
    
    try:
        # Ini adalah satu-satunya baris yang menjalankan seluruh logika kodemu
        df = data_loader.load_app_dataset()
        
        # Jika kode sampai ke sini, BERARTI TIDAK ADA ERROR
        print("✅ SUKSES BESAR! Kode berjalan tanpa masalah.")
        print(f"📊 Total data yang berhasil diproses: {len(df)} baris")
        print(f"📋 Kolom yang berhasil dibuat: {list(df.columns)}")
        
        # Cek sampel data untuk memastikan fungsi ubah_* bekerja
        print("\n--- Sampel 3 Baris Pertama ---")
        print(df[['app_name', 'installs_formatted', 'installs_bucket', 'rating_bucket']].head(3))
        
    except KeyError as e:
        # Ini akan muncul JIKA ADA kolom di kodemu yang tidak ada di CSV
        print(f"❌ GAGAL! Kode mencoba mengakses kolom yang tidak ada di CSV.")
        print(f"   Detail Error: Kolom {e} tidak ditemukan.")
        print("   Solusi: Cek file CSV kamu, atau tambahkan pengecekan 'if' di kode.")
        
    except Exception as e:
        # Ini untuk error lain (misal: file tidak ditemukan, tipe data aneh)
        print(f"❌ GAGAL! Terjadi error tidak terduga: {e}")

if __name__ == "__main__":
    buktikan_kode()