import pandas as pd
import os
os.chdir(r"C:\Users\ASUS\OneDrive\Masaüstü\python\02-pandas")   # dizüstü yolu
print(os.getcwd())


#%% Hazırlık (hazır verildi, sadece çalıştır)
# Aceleyle tutulmuş bir süt defteri: boşluklar ve yazım hatası var. Sen temizleyeceksin.
# Sorular birbirinin üstüne kuruluyor. Bu hücreyi tekrar çalıştırırsan
# defter başa döner; o zaman Soru 1'den itibaren hücreleri sırayla tekrar çalıştır.
defter = pd.DataFrame({
    "tarih": ["13.12.2026", "13.12.2026", "13.12.2026", "14.12.2026", "14.12.2026",
              "14.12.2026", "15.12.2026", "15.12.2026", "15.12.2026", "16.12.2026"],
    "kupe": ["TR-0157", "TR-0212", "TR-0348", "TR-0157", "TR-212",
             "TR-0348", None, "TR-0212", "TR-0348", "TR-0157"],
    "litre": ["25.5", "30.0", "9.5", None, "31.5", "17.0", "28.0", "29.0", None, "24.0"],
})
print(defter)


#%% Soru 1 - En yüksek ölçüm neden yanlış? (dtype, astype)
# a) Bütün sütunların tipini yazdır.
# b) litre'nin en yükseğini yazdır. Tabloda 31.5 varken neden bu çıktı? Yorum satırına yaz.
# c) litre'yi ondalıklı sayıya çevir, KALICI olsun. Tipini ve en yükseğini tekrar yazdır.
#
# Beklenen çıktı:
# tarih    str
# kupe     str
# litre    str
# dtype: object
# 9.5
# float64
# 31.5

# Yorumun: tipi str oldugundan düzgün sıralanmıyor ama neden diğer değerler değilde 9.5 döndü bilemedim

print(defter.dtypes)

print(defter.litre.max())

defter["litre"] = defter.litre.astype("float64")

print(defter.dtypes)

print(defter.litre.max())


#%% Soru 2 - Boşluklar nerede? (eksik değerler)
# a) litre'si boş olan satırları yazdır.
# b) litre'de kaç boş var? Tek sayı yazdır.
# c) kupe'de kaç boş var? Tek sayı yazdır.
#
# Beklenen çıktı:
#         tarih     kupe  litre
# 3  14.12.2026  TR-0157    NaN
# 8  15.12.2026  TR-0348    NaN
# 2
# 1


print(defter[pd.isnull(defter.litre)])

print(defter.litre.isnull().sum())

print(defter.kupe.isnull().sum())




#%% Soru 3 - Üç inek mi, dört inek mi? (replace)
# a) Her küpeden kaç satır olduğunu yazdır. Çiftlikte üç inek var, tablo kaç gösteriyor?
# b) Hatalı küpeyi düzelt, KALICI olsun. a'daki sayımı tekrar yazdır.
#
# Beklenen çıktı:
# kupe
# TR-0157    3
# TR-0212    2
# TR-0348    3
# TR-212     1
# dtype: int64
# kupe
# TR-0157    3
# TR-0212    3
# TR-0348    3
# dtype: int64


print(defter.groupby("kupe").size())

defter["kupe"] = defter.kupe.replace("TR-212", "TR-0212")

print(defter.groupby("kupe").size())



#%% Soru 4 - Küpesi okunamayan ölçüm (fillna)
# Dikkat: Soru 3'teki sayımların toplamı 9, tabloda ise 10 satır var. Kayıp satır hangisi?
# a) Boş küpeyi "bilinmiyor" yap, KALICI olsun, defter'i yazdır.
# b) Yorum satırına yaz: groupby o satıra ne yapmıştı?
#
# Beklenen çıktı (yalnız değişen satır):
# 6  15.12.2026  bilinmiyor   28.0

# Yorumun: demekki değer null olduğunda groupby hiç almıyor tüm satırı 

defter["kupe"] = defter.kupe.fillna("bilinmiyor")
print(defter.loc[defter.kupe == "bilinmiyor"])

print(defter.groupby("kupe").size())





#%% Soru 5 - Boş litreye 0 yazılır mı? (veri gözü)
# a) litre ortalamasını olduğu gibi yazdır.
# b) Boşları 0 ile doldurulmuş haliyle ortalamayı yazdır. defter DEĞİŞMESİN.
# c) Yorum satırına yaz: hangisi doğru, 0 yazmak ne demek olur?
#
# Beklenen çıktı:
# 24.3125
# 19.45

# Yorumun: 0 yazmak dogru değil sonuçta inek o gün sağıldı ve bir değeri var ona sıfır girersek ortalama gereksiz düşer

print(defter.litre.mean())

print(defter.litre.fillna(0).mean())



#%% Soru 6 - Temiz defterden inek özeti (hepsi bir arada)
# "bilinmiyor" satırını dışarıda bırak. Kalan inekler için litre'nin size, count ve mean
# değerlerini tek tabloda topla, ortalamaya göre ÇOKTAN AZA sırala. Adı ozet olsun, yazdır.
# Sonra yorum satırına yaz: size ile count neden iki inekte farklı?
#
# Beklenen çıktı:
#          size  count       mean
# kupe
# TR-0212     3      3  30.166667
# TR-0157     3      2  24.750000
# TR-0348     3      2  13.250000

# Yorumun: anladığım kadarıyla count null ları saymıyor 

temiz = defter.loc[defter.kupe != "bilinmiyor"]

ozet = temiz.groupby("kupe").litre.agg(["size", "count", "mean"]).sort_values("mean", ascending=False)

print(ozet)
