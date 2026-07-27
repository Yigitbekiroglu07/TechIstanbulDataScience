## Python Değişkenler

print("Hello TechIstanbul")
x = 5 # İnteger - int Tam sayı
y = 5.5 #float Kesirli sayı
z = "5" # String - str Karakter - Semboller

yigit_10 = str(x+y)

print(type(yigit_10))

## Örnekler

a = "Kullanici Adi"
b = "Şifre"
c = "Doğum Tarihi"

print(a,b,c, sep="\n", end="\n")

print("Yiğit Alperen",end="\n")
print("Bekiroğlu")

isim = "Yiğit Alperen"
soy_isim = "Bekiroğlu"
hobi = "Tenis oynamak."
felsefe = "Hayat sevince güzel."
soy_isim = input("Soy Adınız : ")
hobi = input("Hobileriniz : ")
felsefe = input("Felsefe : ")


isim = input("Adınız : ")


print("Adınızın",isim,"olduğuna emin misiniz?")

## Hesap Makinası

sayi_1 = float(input("Sayı : "))
sembol = input("Yapılacak işlem : ")
sayi_2 = float(input("Sayı : "))

if sembol == "+":
  print(sayi_1+sayi_2)
elif sembol=="-":
  print(sayi_1-sayi_2)
elif sembol=="*":
  print(sayi_1*sayi_2)
elif sembol=="/":
  print(sayi_1/sayi_2)
else:
  print("Hatalı işlem yaptınız.")
  
## Hesaba giriş uygulaması

kullanici_adi = input("Kullanıcı adı : ")
sifre = input("Şifre : ")

belirlenmis_kullanici_adi = "yigitalperenbekiroglu07"
belirlenmis_sifre = "Python"

if belirlenmis_kullanici_adi != kullanici_adi or belirlenmis_sifre != sifre:
  print("Kullanıcı adınız veya şifreniz hatalı!")
else:
  print("Giriş başarılı!")
  

## Belge Hesaplama Aracı

ögrencinin_notu = float(input("Lütfen notunuzu giriniz : "))

if ögrencinin_notu >= 85 and ögrencinin_notu <=100:
  print("Takdir belgesi almaya hak kazandınız.")
elif ögrencinin_notu >=70 and ögrencinin_notu < 85:
  print("Teşekkür belgesi almaya hak kazandınız.")
elif ögrencinin_notu < 70 and ögrencinin_notu >= 45:
  print("Belgesiz sınıfı geçtiniz.")
elif ögrencinin_notu < 45 and ögrencinin_notu >= 0:
  print("Sınıfta kaldınız.")
else:
  print("Hatalı değer girdiniz.")
