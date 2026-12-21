import pandas as pd
import os
os.chdir(r"C:\Users\Administrator\Desktop\python\02-pandas")
print(os.getcwd())


#%% Hazırlık (hazır verildi, sadece çalıştır)
sut = pd.read_csv("sut.txt", sep=";")
inekler = pd.read_csv("inekler.csv", index_col=0)

# concat örneği için: sonraki iki günün ölçümleri ayrı bir tabloda geldi (sut ile aynı sütunlar).
sut_yeni = pd.DataFrame({
    "tarih": ["11.12.2026", "11.12.2026", "12.12.2026"],
    "kupe": ["TR-0157", "TR-0348", "TR-0212"],
    "litre": [25.0, 19.5, 30.5],
})
print(sut_yeni)

# Beklenen çıktı:
#         tarih     kupe  litre
# 0  11.12.2026  TR-0157   25.0
# 1  11.12.2026  TR-0348   19.5
# 2  12.12.2026  TR-0212   30.5


#%%ders
# Bu hücreyi Ctrl+Enter ile çalıştırınca ekrana yalnız EN SON satırın sonucu gelir; aradaki satırlar sessizce çalışır.
#   Ortadaki bir satırın sonucunu görmek için satırı seçip F9, ya da her örneği kendi #%% hücresine koy.


#Renaming
# rename: sütun ya da index adlarını değiştirir; neyin neye döneceğini sözlükle verirsin {eski: yeni}.
#   Yeni DataFrame döndürür, sut değişmez (fillna/replace gibi). Kalıcı olsun istersen geri atarsın: sut = sut.rename(...)

sut.rename(columns={"litre": "litreler"})
# columns= sütun adlarını değiştirir: litre -> litreler. Sözlükte olmayan sütunlar (tarih, kupe) aynen kalır.
#   Asıl kullanımı: başka kaynaktan gelen tablonun sütun adlarını kendi adlarına uydurmak. concat sütunları ada göre
#   eşleştirdiği için adlar tutmazsa (litre / litreler) iki ayrı sütun oluşur ve boş kalan yerler NaN olur.

sut.rename(index={0: "ilk_giris", 1: "son_giris"})
# index= satır adlarını değiştirir: 0 ve 1 yeni ad aldı, 2-5 sözlükte olmadığı için aynı kaldı.
#   Satır adını tek tek değiştirmek nadirdir; Kaggle'ın dediği gibi anlamlı bir sütunu set_index ile index yapmak
#   çoğu zaman daha pratik (inekler'de küpe gibi).

sut.rename_axis("sutler", axis="rows").rename_axis("bilgiler", axis="columns")
# rename_axis: değerleri değil, eksenin kendi adını koyar. Satır ekseninin adı 'sutler' (index'in üstünde görünür),
#   sütun ekseninin adı 'bilgiler' (sütun başlıklarının solunda). Zincirleme yazılmış: ilki yeni tablo döndürüyor,
#   ikincisi onun üstünde çalışıyor.
# Eksen adını aslında set_index'te de gördün: sut.set_index("kupe") index'e otomatik 'kupe' adını verir
#   (join çıktısında tablonun üstünde tek başına 'kupe' yazan satır).


#Combining
# Üç birleştirme yolu, basitten karmaşığa: concat (alt alta), join (index'e göre yan yana),
#   merge (herhangi bir sütuna göre yan yana). Kaggle merge'ü atlıyor; gerçek işte en çok o kullanılır
#   ve SQL'deki JOIN'in pandas karşılığıdır (DataLemur'da sıradaki ders).

pd.concat([sut, sut_yeni])
# concat: aynı sütunlara sahip tabloları alt alta ekler (ikinci kağıdı birincinin altına zımbalamak).
#   Tablolar liste içinde verilir, istersen üç dört tane: burada 6 + 3 = 9 satır.
# Dikkat: her tablo kendi index'ini taşır; 0-5'ten sonra yine 0-2 gelir. Bu tabloda .loc[0] iki satır döndürür
#   (8 ve 11 Aralık'ın TR-0157 ölçümü). Kaggle çıktısında 79797 satırın son index'inin 38915 olması da bundan.

pd.concat([sut, sut_yeni], ignore_index=True)
# ignore_index=True eski numaraları atar, 0-8 diye baştan numaralar. sut'taki gibi satır numarasının
#   bir anlamı yoksa birleştirirken bunu kullan.


left = sut.set_index("kupe")
# join: iki tabloyu yan yana ekler, satırları index'e göre eşleştirir. O yüzden önce ortak anahtarı (küpe)
#   index yapıyoruz; inekler zaten küpe index'li (okurken index_col=0).

print(left.join(inekler))
# Her ölçümün yanına ineğin ırkı ve doğum yılı geldi. Bir inek solda birden çok satırda olsa da
#   (TR-0212 üç kez) bilgisi her satırına kopyalanır.
# join soldaki tablonun bütün satırlarını korur; sağda eşleşme bulamayan satırın irk/dogum_yili'si NaN olur.
#   Ders 5'teki TR-212 yazım hatası düzeltilmeseydi o ölçümün ırkı NaN çıkardı. SQL'de bunun adı LEFT JOIN, NaN yerine NULL.
# print'li satır hücrenin sonunda olmasa da ekrana basar; print'siz satırı yalnız hücrenin sonundaysa görürsün.

left.join(inekler, on="kupe")
# on=: soldaki tablonun hangi sütununun sağdaki index'le eşleşeceğini söyler; böylece set_index'e gerek kalmaz.
#   Ama burada left'te küpe zaten index; on="kupe" o index'i buluyor ve sonuç bir üstteki satırla aynı.
#   Kısa yolun asıl yeri küpenin hâlâ sütun olduğu tablo (sut): küpe sütun olarak kalır, satır numaraları 0-5 korunur.
# Aynı adlı sütun iki tarafta da varsa join hata verir: "columns overlap but no suffix specified".
#   Sütunlara ek koymak gerekir. Kaggle: lsuffix='_CAN', rsuffix='_UK'. pandas 3'te bunlar uyarı verir (kaldırılacak);
#   yeni yazım tek parametre: suffixes=('_ilk', '_yeni'), ilk ek sol tabloya, ikincisi sağ tabloya.
