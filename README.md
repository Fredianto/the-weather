# Weather Forecast Program

Program Python untuk menampilkan ramalan cuaca Jakarta untuk 5 hari ke depan menggunakan OpenWeatherMap API.

## Output yang Diharapkan

```
Weather Forecast:
Fri, 23 Apr 2021: 16.72°C
Sat, 24 Apr 2021: 18.57°C
Sun, 25 Apr 2021: 22.35°C
Mon, 26 Apr 2021: 20.42°C
Tue, 27 Apr 2021: 23.46°C
```

## Cara Menggunakan

### 1. Install Dependencies

```bash
pip install requests
```

### 2. Dapatkan API Key

API key yang disediakan sudah tidak valid atau expired. Untuk mendapatkan API key baru:

1. Kunjungi https://openweathermap.org/api
2. Klik "Sign Up" dan buat akun gratis
3. Setelah login, pergi ke bagian "API keys"
4. Copy API key Anda
5. Paste API key tersebut di file `weather_forecast.py` baris 9

**Catatan:** API key baru mungkin memerlukan beberapa jam untuk diaktifkan.

### 3. Jalankan Program

```bash
python weather_forecast.py
```

## Fitur

- Menampilkan ramalan cuaca Jakarta untuk 5 hari
- Menggunakan OpenWeatherMap API (gratis)
- Menampilkan satu suhu rata-rata per hari
- Format output sesuai spesifikasi

## Troubleshooting

### Error 401: Unauthorized
- API key tidak valid atau belum diaktifkan
- Pastikan API key sudah benar
- Tunggu beberapa jam setelah membuat API key baru

### ModuleNotFoundError: No module named 'requests'
- Jalankan: `pip install requests`
