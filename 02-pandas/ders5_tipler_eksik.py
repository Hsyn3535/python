import pandas as pd
import os
os.chdir(r"C:\Users\Administrator\Desktop\python-ogrenme\02-pandas")
print(os.getcwd())


#%% Hazırlık (hazır verildi, sadece çalıştır)
sut = pd.read_csv("sut.txt", sep=";")
inekler = pd.read_csv("inekler.csv", index_col=0)

# Eksik değer örnekleri için sut'un bir kopyası; sut.txt'ye ve sut'a dokunmuyoruz.
# copy() şart: yazmazsan sut_eksik ile sut aynı tablonun iki adı olur,
# birinde boşalttığın hücre ötekinde de boşalır.
sut_eksik = sut.copy()
sut_eksik.loc[2, "litre"] = None      # 09.12 TR-0157: kova devrildi, ölçüm alınamadı
sut_eksik.loc[5, "kupe"] = None       # 10.12: küpe okunamadı, hangi inek olduğu yazılmadı
sut_eksik.loc[3, "kupe"] = "TR-212"   # yazım hatası: baştaki 0 unutulmuş (replace örneği için)
print(sut_eksik)

# Beklenen çıktı:
#         tarih     kupe  litre
# 0  08.12.2026  TR-0157   24.5
# 1  08.12.2026  TR-0212   31.0
# 2  09.12.2026  TR-0157    NaN
# 3  09.12.2026   TR-212   29.5
# 4  09.12.2026  TR-0348   18.0
# 5  10.12.2026      NaN   30.0



#%%Ders

#Dtypes
# dtype: bir sütunun (Series'in) veri tipi. Bir sütundaki bütün değerler aynı tiptedir; pandas işlemleri bu tipe göre çalışır.
#   float64 = ondalıklı sayı, int64 = tam sayı, str = metin. Kaggle'daki eski pandas metni object diye gösterir, pandas 3 str der.

sut.litre.dtype
# litre ondalıklı sayı: dtype('float64').

sut.dtypes
# dtypes (çoğul): bütün sütunların tipi tek seferde. tarih str, kupe str, litre float64.
# Dikkat: tarih metin olarak okundu, takvim tarihi değil. Metin soldan sağa karakter karakter sıralanır:
#   aynı ay içinde doğru çıkar (18 Aralık'taki value_counts().sort_index() bu yüzden doğruydu), ama "01.01.2027"
#   metin olarak "08.12.2026"dan önce gelir. Gerçek tarih için pd.to_datetime gerekir (Forest hazırlığında var).

inekler.dogum_yili.astype("int64")
# astype: sütunu başka bir tipe çevirip yeni Series döndürür; inekler değişmez.
# Dikkat: dogum_yili zaten int64, bu satır bir şey değiştirmez. Kaggle'daki gibi tam sayıdan ondalıklıya:
#   astype("float64") -> 2019 yerine 2019.0.
# Tersi küsuratı keser, yuvarlamaz: sut.litre.astype("int64") 24.5'i 24 yapar (DataLemur 208'deki tam sayı bölmesi gibi).

sut.index.dtype
# index'in de tipi var: sut'un satır numaraları int64. inekler'de index küpe olduğu için orada str.

#Missing data
# Boş hücre NaN ("Not a Number") olarak görünür; SQL'deki NULL'ın karşılığı.
# pd.isnull(...) her hücre için "boş mu" sorusuna True/False verir; pd.notnull(...) tersini.
#   Metot olarak da yazılır: sut_eksik.litre.isnull()

sut_eksik[pd.isnull(sut_eksik.litre)]
# True/False sonucunu köşeli paranteze verince yalnız boş satırlar kalır (loc'taki koşullu seçimin aynısı).
#   SQL: WHERE litre IS NULL. Kaç boş var: sut_eksik.litre.isnull().sum() -> 1 (True 1, False 0 sayılır).
# NaN hesaba karışmaz: sut_eksik.litre.mean() 5 dolu ölçümün ortalaması, 26.6. SQL'de AVG ve COUNT(sütun) da NULL'ı atlar.


sut_eksik.kupe.fillna("bilinmiyor")
# fillna: boşları verilen değerle doldurur, yeni Series döndürür (sut_eksik değişmez; kalıcı olsun istersen sütuna geri atarsın).
# Yazıyla doldurmak metin sütununda anlamlı. Sayı sütununa yazı koyarsan sütun karışık (object) tipe döner ve
#   mean() hata verir; pandas 3 de "ileride hata olacak" diye uyarır.
# Sayı sütunundaki boşa ne konacağı alan kararıdır: 0 "inek süt vermedi" demek olur. Çoğu zaman NaN bırakmak en dürüstü.


sut_eksik.kupe.replace("TR-212" ,"TR-0212")
# replace: bir değeri başka bir değerle değiştirir, fillna gibi yeni Series döndürür. Asıl kullanımı yazım hatası düzeltmek;
#   burada baştaki 0'ı unutulmuş TR-212'yi doğru küpeye çeviriyor.

