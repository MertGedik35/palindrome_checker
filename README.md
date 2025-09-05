Palindrom Kontrolü – Ayrıntılı Senaryo ve Kurallar

*************************************************************************

1) Girdi Alma

İstenecek veri: Tek satır serbest metin (kelime, cümle veya sayı dizisi).

Boş giriş: Kullanıcı sadece Enter veya yalnızca boşluk girerse “geçersiz giriş” uyarısı ver; tekrar iste.

Çıkış opsiyonu (isteğe bağlı): Kullanıcı q veya quit yazarsa program sonlanabilir.

*************************************************************************

2) Normalizasyon Kuralları (Karşılaştırma için dönüşüm)

Aşağıdaki kararları bilinçli seç ve tutarlı uygula (seçimini yorumlarda belirt):

Harf duyarsızlık: Büyük/küçük farkını yok say. (Öneri: casefold mantığı)

Boşluklar: Tüm iç boşlukları yok say (sadece baş/son değil).

Noktalama ve semboller:

Seçenek A: Sadece alfa-nümerik karakterleri dikkate al (harf + rakam), diğer her şeyi yok say.

Seçenek B: Noktalama işaretlerini de dahil et (daha katı kontrol)—genelde A önerilir.

Türkçe/Unicode politikası:

Karar ver: Tüm Unicode harflerini (â, ğ, ş, İ vb.) harf sayıp koru mu, yok say mı? Genellikle koru ve casefold uygula.

Boş-kalan içerik: Normalizasyon sonrası dize boş kalırsa “geçersiz giriş” de diyebilirsin (tercih).

Örnek:
Girdi: "Ey, edip Adanada pide ye!"
Normalizasyon (A seçeneği): eyedipadanadapideye

*************************************************************************

3) Ters Çevirme / Karşılaştırma Stratejisi

İki yöntemden birini seç (ikisini de yorumlarda kıyasla):

Yöntem 1 – Kopyalı kıyas:

Normalleştirilmiş metnin tersini çıkar.

normal == tersi ise palindromdur.

Zaman: O(n) • Ek bellek: O(n)

Yöntem 2 – Çift uçlu kıyas (two-pointer):

Baş (L) ve son (R) indekslerden ortaya doğru ilerle.

Eşleşmeyen ilk çifti bulursan palindrom değil; sonuna kadar eşleşirse palindrom.

Zaman: O(n) • Ek bellek: O(1)

(İsteğe bağlı) Filtreleme yapmadan doğrudan “geçersiz karakterleri atlayarak” da ilerleyebilirsin (örn. boşluk/noktalama gördüğünde L ve/veya R’yi kaydır).

*************************************************************************

4) Sonuç Üretimi

Palindrom ise: "Palindromdur"

Değilse: "Palindrom değildir"

(İsteğe bağlı) Açıklama modu: Normalizasyon öncesi/sonrası gösterimi, karşılaştırmada kaç karakterin yok sayıldığı gibi özetler yazdır.

Kenar Durumları (Mutlaka test et)

Tek karakter: "x" → palindrom

Boşluklar: " " → geçersiz giriş

Karışık boşluk: "k a y a k" → palindrom

Noktalama: "A man, a plan, a canal: Panama" → palindrom (A seçeneğiyle)

Rakamlar: "12321" → palindrom, "12021" → değil

Karma: "ab12 21ba" → palindrom

Türkçe büyük/küçük: "AdA", "İİi" → karara göre palindrom değerlendirmesi

Emoji/simge: Politikan ne? (A seçeneğinde yok sayılır.)

Uzun metin: Performans için O(n) beklenir.

Kabul Kriterleri (Acceptance Criteria)

Girilen geçerli metin için:

Normalizasyon stratejisi tutarlı uygulanmalı.

Doğru palindrom kararı verilmelidir.

Geçersiz giriş (boş/yalnızca boşluk) durumunda uyarı verilmelidir.

Program hata vermeden ardışık denemeleri (isteğe bağlı döngü) yönetebilmelidir.

Zaman karmaşıklığı O(n); seçime göre ek bellek O(n) veya O(1).

İsteğe Bağlı Genişletmeler

Yaklaşık palindrom: En fazla 1 karakter fark/atlama toleransı (ör. “abca” → tek silmeyle palindrom).

En uzun palindrom alt dize (LPS) bulma (ileri seviye).

Toplu kontrol: Çoklu satır girişini sırayla değerlendir.

Raporlama: Normalizasyon öncesi/sonrası, atlanan karakter sayıları, ilk uyuşmazlık konumu.

*************************************************************************

Örnek Test Seti (Beklenen çıktılar)

kayak → Palindromdur

Ada → Palindromdur

ey edip adanada pide ye → Palindromdur

python → Palindrom değildir

12321 → Palindromdur

12 3 21 → Palindromdur

A!b@b#a → Palindromdur (A seçeneğinde)

→ Geçersiz giriş