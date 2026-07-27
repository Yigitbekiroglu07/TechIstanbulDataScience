"""
Ödev #1 - Bilmece Uygulaması
Giriş
Bu ödevde amaç, kullanıcı ile etkileşim kuran basit bir bilmece uygulaması geliştirmektir.
Uygulama sayesinde programlama dersinde öğrenilen temel konular olan değişken
tanımlama, kullanıcıdan veri alma, matematiksel işlemler ve koşul ifadeleri (if-else) birlikte
kullanılacaktır.
Program çalışmaya başladığında ilk olarak gizli bir sayı belirlenir. Bu sayı X değişkeninde
saklanır ve kullanıcı tarafından görülmez. Daha sonra ekrana "Aklımdan bir sayı tuttum,
hadi bil!" şeklinde bir mesaj yazdırılır ve kullanıcıdan bir sayı girmesi istenir. Kullanıcının
girdiği değer Y değişkenine kaydedilir.
Kullanıcının girdiği sayı doğrudan gizli sayı ile karşılaştırılmaz. Bunun yerine önce belirli bir
matematiksel işlem uygulanır. İlk olarak girilen sayı kendisiyle çarpılır (Y × Y). Daha sonra
elde edilen sonuçtan yine kullanıcının girdiği sayı (Y) çıkarılır. Böylece aşağıdaki işlem
gerçekleştirilmiş olur:
Sonuç = (Y × Y) − Y
Örneğin kullanıcı 10 sayısını girerse işlem şu şekilde yapılır:
● İlk olarak 10 × 10 = 100 hesaplanır.
● Daha sonra 100 − 10 = 90 işlemi gerçekleştirilir.
● Elde edilen sonuç 90 olur.
Hesaplanan sonuç daha sonra programın başında belirlenen gizli X değeri ile karşılaştırılır.
Eğer iki değer birbirine tamamen eşitse kullanıcı doğru tahminde bulunmuş kabul edilir ve
100 puan kazanır.
Eğer hesaplanan sonuç gizli sayı ile tam olarak aynı değilse, iki sayı arasındaki fark
hesaplanır. Bu farkın büyüklüğüne göre kullanıcıya farklı geri bildirimler verilir. Sonuç gizli
sayıya 10 veya daha az farkla yakınsa kullanıcı 50 puan kazanır. Eğer fark 11 ile 50
arasında ise kullanıcıya "Yaklaştın, yeniden dene." mesajı gösterilir. Fark 50'den büyük
olduğunda ise kullanıcının tahmini gizli sayıdan oldukça uzak olduğu kabul edilir ve
"Kaybettiniz." mesajı ekrana yazdırılır.

"""

# 1. Gizli sayıyı belirleme (X)
X = 90  # Örnek olarak 90 belirlendi

# 2. Kullanıcıdan sayı alma (Y)
print("Aklımdan bir sayı tuttum, hadi bil!")
Y = int(input("Bir sayı giriniz: "))

# 3. Matematiksel işlem: Sonuç = (Y * Y) - Y
sonuc = (Y * Y) - Y

# 4. Mutlak farkı hesaplama
fark = abs(sonuc - X)

# 5. Koşul kontrolleri ve geri bildirim
if sonuc == X:
    print("Tebrikler! Doğru tahmin. 100 puan kazandınız.")
elif fark <= 10:
    print("Çok yaklaştınız! 50 puan kazandınız.")
elif 11 <= fark <= 50:
    print("Yaklaştın, yeniden dene.")
else:
    print("Kaybettiniz.")