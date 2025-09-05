def check_palindrome(word):
    return word[::-1]

while True:
    # Kullanıcıdan Veri Alma
    text = input("Palindrom kontrolü için kelime, cümle veya sayı giriniz (çıkış için 'q'): ")

    # Çıkış işlemi
    if text.lower() == 'q':
        print("Çıkış yapıldı.")
        break

    # Girdi içindeki boşluk ve büyük-küçük harf standardı
    vocabulary = text.strip().casefold()

    # Girdi kontrolü
    if not vocabulary:
        print("Herhangi bir dizi girmediniz!!")
    elif vocabulary == check_palindrome(vocabulary):
        print(f"'{text}' → Palindromdur")
    else:
        print(f"'{text}' → Palindrom değildir")
