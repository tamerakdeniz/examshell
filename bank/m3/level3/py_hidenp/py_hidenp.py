def hidenp(small: str, big: str) -> bool:
    matched_count = 0
    for char in big:
        if matched_count == len(small):
            return True
        if char == small[matched_count]:
            matched_count += 1

    if matched_count == len(small):
        return True
    return False


# ALGORİTMA NASIL KURULUR?
# 1. Alt dizi arandığını fark et: Harfler yan yana olmak zorunda değil,
#    fakat small içindeki sıraları big içinde korunmalı.
# 2. matched_count ile kaç harfin eşleştiğini tut. Aynı sayı, small içinde
#    sırada aranan harfin indeksidir; başlangıç değeri sıfırdır.
# 3. big metnini soldan sağa gez. Bütün harfler zaten eşleşmişse True döndür;
#    bu kontrol small sınırının dışına erişmeyi de önler.
# 4. Geçerli karakter aranan harfse matched_count değerini bir artır.
#    Değilse sayacı değiştirme; sonraki karakterde aynı harfi aramaya devam et.
# 5. Tarama sonunda matched_count, len(small) değerine eşitse True döndür.
#    Daha küçükse aranan harflerin tamamı bulunamamıştır; False döndür.
# Örnek: small='abc', big='a1b2c' için sayaç 1, 1, 2, 2, 3 olur.
# small boşsa aranacak harf yoktur; big boş olsa bile sonuç True olur.

# DÖNGÜ ADIMLARINI İZLEME
# Tablolarda x -> y, tur başındaki değerden tur sonundaki değere
# geçişi gösterir. for değişkeni, o turda alınan elemandır.
#
# Çağrı: hidenp('abc', 'a1b2c')
# Sabitler: small='abc', big='a1b2c', len(small)=3.
# Başlangıç: matched_count=0.
# Tur | char | Aranan small[matched_count] | matched_count
# 1   | 'a'  | small[0]='a'                | 0 -> 1
# 2   | '1'  | small[1]='b'                | 1 -> 1
# 3   | 'b'  | small[1]='b'                | 1 -> 2
# 4   | '2'  | small[2]='c'                | 2 -> 2
# 5   | 'c'  | small[2]='c'                | 2 -> 3
# Her turun başında matched_count == 3 kontrolü henüz False olur.
# Son turdan sonra big biter; döngü dışındaki 3 == 3 kontrolü True olur.
# Dönüş: True. Arada atlanan karakterler sayacı değiştirmez.
