parola = input("Parola belirleyiniz : ")

### Tüm harflerin kontrol edilmesini istersek if kullanmalıyız. else if kullanırsak o blok içerisine girmez.

if 'a' in parola:
  print("a harfi kullanmayın!")
if "b" in parola:
  print("b harfi kullanmayın!")
if "c" in parola:
  print("c harfi kullanmayın!")
  
parola = input("Parola belirleyiniz : ")


## For Döngüsü

semboller = "!+%&()?"
sayac = 0

for sembol in semboller:
  if sembol not in parola:
    print("Lütfen sembol kullanın.")
  else:
    break

## For Döngüsü - Örnek 1

sayilar = "0123456789"

for x in sayilar:
  print(x)
  
## For Döngüsü - Örnek 2
  
for sayi in range(10):
  print(sayi)

## For Döngüsü - Örnek 3

for sayi in range(0,101,2):
  print(sayi)
  
## While kullanımı - 1

a = 10
while a==10:
  print("Tech Istanbul ile Veri Bilimi Almak Çok Keyifli :)")
  a = a+1
  print(a)
  
## While kullanımı - 2 

belirlenmis_kullanici_adi = "yigitalperenbekiroglu"
belirlenmis_sifre = "techistanbul"

while True:
  kullanici_adi = input("Kullanıcı adınızı giriniz : ")
  sifre = input("Şifrenizi giriniz : ")

  if belirlenmis_kullanici_adi != kullanici_adi:
    print("Kullanıcı adınız hatalı!")
  elif belirlenmis_sifre != sifre: # if yerine elif yazıldı çünkü 60.satır sağlamazsa döngüden çıkması yerine bu satıra geçsin istedik.
    print("Şifreniz hatalı!")
  else:
    break
    print("Giriş başarılı!")

print("Program sonlandırıldı!")

## Fonksiyonlar - Örnek 1

def toplama(ilksayi,ikincisayi):
  topla = ilksayi + ikincisayi
  print(topla)


ilksayi = int(input("İlk sayiyi giriniz : "))
ikincisayi = int(input("İkinci sayiyi giriniz : "))

toplama(ilksayi,ikincisayi)

## Fonksiyonlar - Örnek 2

def hipo(a,b,c):

  if a**2 + b**2 == c**2:
    return "Bu üçgen dik üçgendir."
  else:
    return "Bu üçgen dik değildir."


a = int(input("a değerini girin : "))
b = int(input("b değerini girin : "))
c = int(input("c değerini girin : "))
hipo(a,b,c)


isim = input("Ad : ")
soy_ad = input("Soyad : ")



ekrana_basilacak_yazi = """

Adı   : {}
Soyad : {}


""".format(isim,soy_ad)

print(ekrana_basilacak_yazi)

## Liste Örneği -1

liste = ["Yiğit",5,1.9,["bekiroglu",3,5.4]]
liste += ["Yiğit"]
print(liste[3][1])

yigit = "yigit"
yigit += " bekiroglu"
print(yigit)

## Liste Örneği -2

sehirler = ["İstanbul","Ankara","Adana","Konya"]

for a in sehirler:
  print(a)

giris = input("\n\nŞehir ekleyiniz: ")
sehirler +=[giris]

## Sözlük Veri Tipi

for b in sehirler:
  print(b)
  
sözlük = {
    "Dogum":2001,
    "Meslek":"Yazılımcı"
}

print(sözlük["Dogum"])

## Tupple Kullanımı

demet = ("battal",5,1.9)
demet += ("battal")
liste = ["battal",5,1.9]
print(demet,liste)

a = input("Adınız : ")
a = a.lower()

if a == "battal":
  print("Hoş geldin BATTAL")
  
## Set Kullanımı - 1
  
küme = {"Battal","Koc",12,15,20,20}
küme2 = {"Koc",15,"Ahmet",18}
a = "dasdas"

print(bool(a))

yasaklanmis_kimlik = {12,63,84}
siteye_giren_kimlik = {12,1,5,8,3,8,84}
a = set("Battal")
ortak_küme = yasaklanmis_kimlik.intersection(siteye_giren_kimlik)
if bool(ortak_küme):
  print("Siteye yasaklı insanlar giriş yaptı.")

birlesim = yasaklanmis_kimlik.union(siteye_giren_kimlik)
print(birlesim)

## Liste Kullanımı : Listelerde kopyalama yaparken copy fonksiyonu önemlidir.

a = "Yiğit Alperen"
b = a

a += "Bekiroğlu"

liste = ["Battal"]

liste2 = liste.copy()

liste.append("Bekiroğlu")

print(a,b)
print(liste,liste2)

## Liste Kullanımı 2

liste = [5,2,7,9,6,3,6,6,867,53]
#liste.sort()
print(liste)
liste.reverse() ## Listeyi tersine çevirir.
print(liste)

## Sözlük kullanımı

sözlük = {"siyah":"kara","Beyaz":"Ak","Anıt":"Abide","Tane":"Adet","Kırmızı":"Al"}

giris = input("Kelime giriniz : ")
print("Eş anlamlı kelimesi : ",sözlük.get(giris,"Aradığınız kelime bulunamadı!")) ## sözlük.get --> programın hata vermemesi için

for a in sözlük.values():
  print(a)
  
## Sözlük Kullanımı Örneği - Yapay Zekada çok kullanılır.
  
rehber = {
    "battal":{
        "cep":5555555555,
        "is":1212211212,
        "ev":887778787878
    },
    "ahmet":{
        "cep":444444444,
        "is":15151515,
        "ev":9797979797
    },
}

while True:
  isimler = rehber.keys()
  giris = input("Kişi adı :")
  giris = giris.lower()
  if giris in isimler:
    tel = input("Hangi telefon numarasını istiyorsunuz : ")
    tel = tel.lower()
    print(rehber.get(giris).get(tel,"İstediğiniz numara mevcut değildir.")) ## ilk gget fonksiyonunda zaten hata almayacağımız için hata mesajı yazmaya gerek yok.
  else:
    print("İstediğiniz kişi mevcut değildir.")
  cikis = input("Yeniden arama yapmak için enter'a basınız veya çıkış için Q tuşuna basınız.")
  if cikis=="Q" or cikis=="q":
    print("Çıkış yapılıyor.")
    break