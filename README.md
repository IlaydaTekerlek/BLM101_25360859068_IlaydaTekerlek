 BLM101 - Basit CPU ve Komut Yorumlayıcı Simülatörü

Öğrenci Adı Soyadı: İlayda Tekerlek  
Öğrenci Numarası: 25360859068  
Ders: BLM101 - Bilgisayar Mühendisliğine Giriş

KOD NE YAPAR?
Bu projede temel bir işlemcinin (CPU) çalışma mantığını Python ile simüle ettim. Program, kullanıcıdan aldığı basit makine komutlarını sırayla çalıştırır ve her adımda Program Sayacı (PC) ile Akümülatör (ACC) değerlerinin nasıl değiştiğini ekranda gösterir.

Kullanılabilen komutlar şunlardır:
LOAD <sayı>: Yazılan sayıyı doğrudan Akümülatör (`ACC`) içine yükler.
ADD <sayı>: Akümülatördeki mevcut sayıya yeni sayıyı ekler.
SUB <sayı>: Akümülatördeki sayıdan girilen sayıyı çıkarır.
MUL <sayı>: Akümülatördeki sayıyı girilen sayı ile çarpar.
HALT: Programı durdurur ve işlemi bitirir.



ALGORİTMİK MANTIK
Kodun çalışma mantığı 4 adımdan oluşuyor:
1. Komutları Alma: İlk olarak kullanıcıya kaç tane komut gireceği sorulur. Girilen komutlar bir `for` döngüsü ile sırayla `komutlar` listesine kaydedilir.
2. Başlangıç Değerleri: İşlemler başlamadan önce Akümülatör (`acc = 0`) ve sıradaki komutun yerini tutan Program Sayacı (`pc = 0`) sıfır olarak ayarlanır.
3. Komutları Okuma ve Çalıştırma: `while pc < len(komutlar):` döngüsü ile listedeki komutlar tek tek alınır. `split()` fonksiyonu ile komut metni boşluktan ikiye bölünür; ilk parça yapılacak işlemi (`LOAD`, `ADD` vb.), ikinci parça ise işlem yapılacak sayıyı verir. `if-elif` yapısıyla ilgili fonksiyon çağrılarak `acc` değeri güncellenir.
4. Sonucu Gösterme ve Bitirme: Her komut çalıştıktan sonra ekrana güncel `PC` ve `Akümülatör` değeri yazdırılır ve `pc` değeri 1 artırılır. `HALT` komutuna gelindiğinde durum ekrana basılır ve `break` ile döngüden çıkılarak program sonlandırılır.




NASIL ÇALIŞTIRILIR ?
 Gereksinimler
 Bilgisayarınızda "Python 3.x" sürümünün yüklü olması yeterlidir (harici bir kütüphane gerektirmez).

