"""
Ödev #2 - Kütüphane Uygulaması
Giriş
Bu ödevde amaç, küçük bir kütüphanenin kitap hareketlerini yöneten basit bir uygulama
geliştirmektir. Uygulama sayesinde programlama dersinde öğrenilen liste kullanımı,
döngüler, kullanıcıdan veri alma, metin karşılaştırma ve koşul ifadeleri (if-else) bir arada
kullanılacaktır. Ayrıca listeye eleman ekleme ve listeden eleman silme işlemleri de
uygulanmış olacaktır.
Program çalışmaya başladığında kütüphanede hâlihazırda bulunan kitaplar bellekte tutulur.
Her kitap için en az iki bilgi saklanır: kitabın adı ve yazarın adı. Bu kayıtlar program içinde
önceden tanımlanmış birkaç örnek kitapla başlar; böylece uygulama ilk açıldığında liste
boş olmaz.
Kitaplar hazırlandıktan sonra ekrana bir menü yazdırılır. Menüde şu seçenekler yer alır:
● 1 - Kitap Ekle
● 2 - Kitap Çıkar
● 3 - Kitapları Listele
● 4 - Çıkış
Kullanıcıdan bir seçim yapması istenir ve girilen değer bir değişkende saklanır. Seçilen
numaraya göre ilgili bölüm çalıştırılır. Menü, kullanıcı 4 numaralı seçeneği seçene kadar
tekrar tekrar ekrana gelir; yani her işlem tamamlandıktan sonra program ana menüye geri
döner.
Kitapları Listeleme
Kullanıcı 3 numaralı seçeneği seçtiğinde kütüphanede kayıtlı olan bütün kitaplar sırayla
ekrana yazdırılır. Her satırda kitabın sıra numarası, adı ve yazarı görünür. Eğer
kütüphanede hiç kitap kalmamışsa “Kütüphanede kayıtlı kitap bulunmamaktadır.” mesajı
gösterilir.
Kitap Ekleme
Kullanıcı 1 numaralı seçeneği seçtiğinde önce eklenecek kitabın adı, ardından yazarın adı
sorulur. Alınan bu iki bilgi tek bir kayıt hâline getirilerek kitap listesinin sonuna eklenir. İşlem
tamamlandığında ekrana “... kitabı kütüphaneye eklendi.” şeklinde bir onay mesajı
yazdırılır ve program ana menüye döner.
Kitap eklenmeden önce aynı kitabın listede bulunup bulunmadığı kontrol edilir. Aynı ada ve
aynı yazara sahip bir kayıt zaten varsa kitap yeniden eklenmez ve kullanıcıya “Bu kitap zaten kütüphanede kayıtlı.” mesajı gösterilir.

Kitap Çıkarma
Kullanıcı 2 numaralı seçeneği seçtiğinde kitap alma işlemi başlar. Bu bölümde kitap
doğrudan adıyla değil, önce yazar üzerinden bulunur.
İlk olarak kullanıcıdan almak istediği kitabın yazarının adı istenir. Girilen yazar adı, listedeki
bütün kayıtların yazar bilgisiyle tek tek karşılaştırılır. Karşılaştırma yapılırken büyük-küçük
harf farkı dikkate alınmaz.
Eğer girilen yazara ait hiç kitap bulunamazsa ekrana “Bu yazara ait kitap bulunamadı.”
mesajı yazdırılır ve program ana menüye döner.
Eğer yazara ait kitaplar bulunursa, yalnızca o yazarın kitapları 1'den başlayarak
numaralandırılır ve ekrana yazdırılır. Ardından kullanıcıdan almak istediği kitabın
numarasını girmesi istenir. Girilen numara, ekrandaki bu geçici listenin sırasına karşılık
gelir.
Kullanıcının girdiği numara geçerli bir aralıkta değilse (örneğin listede 2 kitap varken 7
girilmişse) “Geçersiz seçim.” mesajı gösterilir ve herhangi bir işlem yapılmadan ana
menüye dönülür.
Numara geçerliyse seçilen kitap kullanıcıya verilmiş kabul edilir. Bu kitap kütüphane
listesinden tamamen silinir ve ekrana “... adlı kitabı aldınız. İyi okumalar.” şeklinde bir
mesaj yazdırılır. Silme işleminden sonra ilgili kitap artık listeleme bölümünde de görünmez.

Örnek
Kütüphanede aşağıdaki kitapların kayıtlı olduğunu varsayalım:
● Kürk Mantolu Madonna - Sabahattin Ali
● İçimizdeki Şeytan - Sabahattin Ali
● Tutunamayanlar - Oğuz Atay
● Çalıkuşu - Reşat Nuri Güntekin
Kullanıcı menüden 2 numaralı seçeneği seçer ve yazar adı olarak “Sabahattin Ali” girer.
Program bu yazara ait kitapları bulur ve ekrana şu şekilde yazdırır:
● 1 - Kürk Mantolu Madonna
● 2 - İçimizdeki Şeytan
Kullanıcı 1 numarasını girdiğinde “Kürk Mantolu Madonna adlı kitabı aldınız. İyi okumalar.”
mesajı gösterilir. Bu işlemden sonra kullanıcı menüden 3 numaralı seçeneği seçerse listede yalnızca üç kitap kaldığını görür; çünkü alınan kitap kütüphaneden silinmiştir.
"""

# Başlangıçta kütüphanede yer alan örnek kitaplar
kutupane = [
    ("Kürk Mantolu Madonna", "Sabahattin Ali"),
    ("İçimizdeki Şeytan", "Sabahattin Ali"),
    ("Tutunamayanlar", "Oğuz Atay"),
    ("Çalıkuşu", "Reşat Nuri Güntekin")
]

while True:
    print("\n--- KÜTÜPHANE UYGULAMASI ---")
    print("1 - Kitap Ekle")
    print("2 - Kitap Çıkar")
    print("3 - Kitapları Listele")
    print("4 - Çıkış")
    
    secim = input("Lütfen yapmak istediğiniz işlemi seçin (1-4): ").strip() # strip() metodu, bir metnin (string) başındaki ve sonundaki gereksiz boşlukları temizlemeye yarar.
    
    # -------------------------------------------------------------------
    # 1. KİTAP EKLEME
    # -------------------------------------------------------------------
    if secim == "1":
        kitap_adi = input("Kitap Adı: ").strip()
        yazar_adi = input("Yazar Adı: ").strip()
        
        # Mükerrer kayıt kontrolü (büyük/küçük harf duyarsız)
        zaten_var = False
        for k_adi, y_adi in kutupane:
            if k_adi.lower() == kitap_adi.lower() and y_adi.lower() == yazar_adi.lower(): # lower() --> büyük/küçük harf farkını ortadan kaldırır.
                zaten_var = True
                break
                
        if zaten_var:
            print("Bu kitap zaten kütüphanede kayıtlı.")
        else:
            kutupane.append((kitap_adi, yazar_adi))
            print(f"'{kitap_adi}' kitabı kütüphaneye eklendi.")

    # -------------------------------------------------------------------
    # 2. KİTAP ÇIKARMA (Yazara Göre Arama & Silme)
    # -------------------------------------------------------------------
    elif secim == "2":
        if not kutupane:
            print("Kütüphanede hiç kitap olmadığı için çıkarma işlemi yapılamaz.")
            continue
            
        yazar_sorgu = input("Çıkarmak istediğiniz kitabın yazarının adı: ").strip()
        
        # Aranan yazara ait kitapları ve orijinal listedeki indekslerini buluyoruz
        yazarin_kitaplari = []
        for index, (k_adi, y_adi) in enumerate(kutupane):
            if y_adi.lower() == yazar_sorgu.lower():
                yazarin_kitaplari.append((index, k_adi, y_adi))
        
        # Yazara ait kitap bulunamadıysa
        if not yazarin_kitaplari:
            print("Bu yazara ait kitap bulunamadı.")
        else:
            # Yazara ait kitapları 1'den başlayarak ekrana listeleme
            print(f"\n'{yazar_sorgu}' yazarına ait bulunan kitaplar:")
            for i, item in enumerate(yazarin_kitaplari, start=1):
                print(f"{i} - {item[1]}")
                
            secilen_no = input("Almak istediğiniz kitabın numarasını girin: ").strip()
            
            # Sayısal veri ve aralık kontrolü
            if secilen_no.isdigit():
                sira = int(secilen_no)
                if 1 <= sira <= len(yazarin_kitaplari):
                    # Seçilen kitabın ana listedeki gerçek indeksini alıyoruz
                    asil_index, silinen_kitap_adi, _ = yazarin_kitaplari[sira - 1]
                    
                    # Kitabı ana kütüphane listesinden silme
                    kutupane.pop(asil_index)
                    print(f"'{silinen_kitap_adi}' adlı kitabı aldınız. İyi okumalar.")
                else:
                    print("Geçersiz seçim.")
            else:
                print("Geçersiz seçim.")

    # -------------------------------------------------------------------
    # 3. KİTAPLARI LİSTELEME
    # -------------------------------------------------------------------
    elif secim == "3":
        if not kutupane:
            print("Kütüphanede kayıtlı kitap bulunmamaktadır.")
        else:
            print("\n--- Kütüphanedeki Kitaplar ---")
            for i, (k_adi, y_adi) in enumerate(kutupane, start=1):
                print(f"{i}. {k_adi} - {y_adi}")
    # -------------------------------------------------------------------
    # 4. ÇIKIŞ
    # -------------------------------------------------------------------
    elif secim == "4":
        print("Programdan çıkılıyor. İyi günler!")
        break
        
    else:
        print("Geçersiz bir seçenek girdiniz. Lütfen 1-4 arasında bir sayı girin.")