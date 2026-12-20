import pandas as pd
import os
os.chdir(r"C:\Users\Administrator\Desktop\python-ogrenme\02-pandas")
print(os.getcwd())


#%% Hazırlık
# Bu hücre tabloları baştan okur. sut bir yerde bozulursa önce bunu tekrar çalıştır.
# Dikkat: Soru 3 ve Soru 8 sut'a yeni sütun ekliyor. Hazırlığı tekrar çalıştırırsan
# o sütunlar gider; o zaman Soru 3'ten başlayarak hücreleri sırayla tekrar çalıştır.
sut = pd.read_csv("sut.txt", sep=";")
inekler = pd.read_csv("inekler.csv", index_col=0)


#%% Soru 1 - Sütü özetle (ders 3)
# sut'taki litre sütunu için üç değeri ayrı ayrı bul ve bu sırayla yazdır:
#   ort:    ortalama
#   medyan: medyan (değerler sıralanınca ortadaki; 6 ölçüm var, çift sayı olunca
#           ortadaki iki değerin ortalaması alınır)
#   aralik: en yüksek ölçüm ile en düşük ölçüm arasındaki fark, tek sayı
#
# Beklenen çıktı:
# 26.583333333333332
# 28.0
# 13.0

ort = sut.litre.mean()
medyan = sut.litre.median()
aralik = sut.litre.max() - sut.litre.min()

print(ort)
print(medyan)
print(aralik)

#%% Soru 2 - Kimler, ne zaman ölçülmüş? (ders 3 + ders 4)
# a) Ölçülen inekleri, her küpe bir kez geçecek şekilde al (adı inek_listesi) ve yazdır.
#    (pandas 3'te metin listesi <ArrowStringArray> başlığıyla görünür, bu normal.)
# b) Kaç farklı inek ölçülmüş? Tek sayı olarak yazdır.
# c) Her tarihte kaç ölçüm yapıldığını bul (adı tarih_sayim) ve yazdır.
#    Dikkat: sıralama sayıya göre DEĞİL, tarihe göre olsun (eskiden yeniye).
#
# Beklenen çıktı:
# <ArrowStringArray>
# ['TR-0157', 'TR-0212', 'TR-0348']
# Length: 3, dtype: str
# 3
# tarih
# 08.12.2026    2
# 09.12.2026    3
# 10.12.2026    1
# Name: count, dtype: int64


inek_listesi = sut.kupe.unique()
print(inek_listesi)

kac_farkli_inek = len(inek_listesi)
print(kac_farkli_inek)

tarih_sayim = sut.tarih.value_counts().sort_index()
print(tarih_sayim)

#%% Soru 3 - Ölçümleri sınıflandır (ders 3: kendi fonksiyonun + map)
# litre değerine göre sınıf döndüren bir fonksiyon yaz, adı sinif_bul olsun:
#   28 ve üstü              -> "yüksek"
#   20 ve üstü, 28'in altı  -> "orta"
#   20'nin altı             -> "düşük"
# a) Tabloya uygulamadan ÖNCE fonksiyonu sınırlarda dene ve sonuçları yazdır:
#    sinif_bul(28), sinif_bul(20), sinif_bul(19.9)
#    (Her dalı test et: >= yerine > yazmak gibi hatalar tam sınırda ortaya çıkar.)
# b) Fonksiyonu map ile litre sütununa uygula, sonucu sut'a "sinif" adlı sütun olarak ekle,
#    sut'u yazdır.
# c) Her sınıftan kaç ölçüm olduğunu yazdır.
#
# Beklenen çıktı:
# yüksek
# orta
# düşük
#         tarih     kupe  litre   sinif
# 0  08.12.2026  TR-0157   24.5    orta
# 1  08.12.2026  TR-0212   31.0  yüksek
# 2  09.12.2026  TR-0157   26.5    orta
# 3  09.12.2026  TR-0212   29.5  yüksek
# 4  09.12.2026  TR-0348   18.0   düşük
# 5  10.12.2026  TR-0212   30.0  yüksek
# sinif
# yüksek    3
# orta      2
# düşük     1
# Name: count, dtype: int64

def sinif_bul(litre):
    if litre >=  28:
        return "yüksek"
    elif litre < 20:
        return "düşük"
    else:
        return "orta"

print(sinif_bul(28))
print(sinif_bul(20))
print(sinif_bul(19.9))

sinif = sut.litre.map(sinif_bul)

sut["sinif"] = sinif

print(sut)

kac_olcum = sut.sinif.value_counts()
print(kac_olcum)





#%% Soru 4 - İnek başına sayım ve ortalama (ders 4: groupby)
# a) Her ineğin kaç kez ölçüldüğünü Series olarak bul (adı olcum_sayisi) ve yazdır.
#    Satır saymanın pandas'taki adını kullan (SQL'deki COUNT(*)).
# b) Her ineğin ortalama sütünü Series olarak bul (adı ort_sut) ve yazdır.
#
# Beklenen çıktı:
# kupe
# TR-0157    2
# TR-0212    3
# TR-0348    1
# dtype: int64
# kupe
# TR-0157    25.500000
# TR-0212    30.166667
# TR-0348    18.000000
# Name: litre, dtype: float64



olcum_sayisi = sut.groupby("kupe").size()
print(olcum_sayisi)

ort_sut = sut.groupby("kupe").litre.mean()
print(ort_sut)



#%% Soru 5 - Tek tabloda inek özeti (ders 4: agg)
# Her inek için ölçüm sayısını, en düşük, en yüksek ve ortalama litreyi TEK bir tabloda topla.
# Adı inek_ozet olsun, yazdır. Sütun sırası: size, min, max, mean.
# Dün öğrendiğin güvenli yazımı kullan: fonksiyon adları tırnak içinde.
# Sonra type(inek_ozet) yazdır: Series mi çıktı, DataFrame mi?
#
# Beklenen çıktı:
#          size   min   max       mean
# kupe
# TR-0157     2  24.5  26.5  25.500000
# TR-0212     3  29.5  31.0  30.166667
# TR-0348     1  18.0  18.0  18.000000
# <class 'pandas.DataFrame'>

inek_ozet = sut.groupby("kupe").litre.agg(["size", "min", "max", "mean"])
print(inek_ozet)

print(type(inek_ozet))




#%% Soru 6 - En verimli iki inek (ders 4: sıralama)
# inek_ozet tablosunu ortalama litreye göre ÇOKTAN AZA sırala ve yalnızca İLK İKİ ineği al.
# Adı en_iyi_iki olsun, yazdır.
# (Soru cümlesinde iki ayrıntı var, ikisini de kaçırma.)
#
# Beklenen çıktı:
#          size   min   max       mean
# kupe
# TR-0212     3  29.5  31.0  30.166667
# TR-0157     2  24.5  26.5  25.500000



en_iyi_iki = inek_ozet.sort_values(by="mean", ascending=False)[:2]          #aklıma bu geldi head(2) de olurmuş
print(en_iyi_iki)




#%% Soru 7 - Her ineğin en iyi günü (ders 4: groupby + apply)
# Her ineğin EN YÜKSEK süt verdiği ölçümü bul. Ders 4 notunda Forest ile yaptığın
# "her yıl ve etiketin en uzun seansı" örneğinin aynısı, sadece veri değişti.
# Sonuçta yalnızca tarih ve litre sütunları kalsın. Adı en_yuksek olsun, yazdır.
#
# Beklenen çıktı:
#               tarih  litre
# kupe
# TR-0157  09.12.2026   26.5
# TR-0212  08.12.2026   31.0
# TR-0348  09.12.2026   18.0

en_yuksek = sut.groupby("kupe").apply(lambda x: x.loc[x.litre.idxmax()]).loc[:, ["tarih", "litre"]]
print(en_yuksek)



#%% Soru 8 - Irkı süt tablosuna taşı (ders 3: map, yeni bilgi + ders 4: iki katlı index)
# Yeni bilgi: map'e fonksiyon yerine bir Series de verebilirsin. O zaman map o Series'i
# sözlük gibi kullanır: sut'taki her küpeyi o Series'in index'inde arar, karşısındaki değeri getirir.
# inekler.irk tam böyle bir Series: index'i küpe, değeri ırk. (Bu, SQL'deki JOIN'in küçük
# kardeşi. Tabloları birleştirmeyi Kaggle ders 6'da göreceksin.)
# a) Bu yolla sut'a "irk" sütunu ekle, sut'u yazdır.
# b) Irk ve inek bazında ortalama litreyi bul (iki sütuna göre grupla). Adı irk_inek olsun, yazdır.
#    Çıktıdaki iki katlı index'e dikkat et.
# c) irk_inek'in index'ini sıradan sütunlara çevirip yazdır.
#
# Beklenen çıktı:
#         tarih     kupe  litre   sinif       irk
# 0  08.12.2026  TR-0157   24.5    orta  Holstein
# 1  08.12.2026  TR-0212   31.0  yüksek  Simental
# 2  09.12.2026  TR-0157   26.5    orta  Holstein
# 3  09.12.2026  TR-0212   29.5  yüksek  Simental
# 4  09.12.2026  TR-0348   18.0   düşük  Holstein
# 5  10.12.2026  TR-0212   30.0  yüksek  Simental
# irk       kupe
# Holstein  TR-0157    25.500000
#           TR-0348    18.000000
# Simental  TR-0212    30.166667
# Name: litre, dtype: float64
#         irk     kupe      litre
# 0  Holstein  TR-0157  25.500000
# 1  Holstein  TR-0348  18.000000
# 2  Simental  TR-0212  30.166667

sut["irk"] = sut.kupe.map(inekler.irk)
print(sut)


irk_inek = sut.groupby(["irk", "kupe"]).litre.mean()
print(irk_inek)

print(irk_inek.reset_index())


#%% Soru 9 - Irka göre ortalama ve yorum (ders 4 + veri gözü)
# a) Irka göre ortalama litreyi bul (adı irk_ort) ve yazdır.
# b) Aşağıya yorum satırı olarak 2-3 cümle yaz:
#    "Simental, Holstein'dan daha çok süt verir" sonucunu bu tablodan çıkarabilir miyiz? Neden?
#    İpucu: her ırkta kaç FARKLI inek var, o inekler kaç yaşında?
#
# Beklenen çıktı:
# irk
# Holstein    23.000000
# Simental    30.166667
# Name: litre, dtype: float64

# Yorumun:
# 1. örneklem küçük en az 30 olmalı yeterli simental holstein girdisi olmalı
# 2. bir sürü bilinmeyen değişken var tek başına bu tablo anlamlı değil

irk_ort = sut.groupby("irk").litre.mean()
print(irk_ort)
