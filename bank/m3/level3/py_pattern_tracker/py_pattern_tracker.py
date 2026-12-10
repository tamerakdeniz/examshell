def pattern_tracker(text: str) -> int:
    pair_count = 0
    char_index = 0
    while char_index < len(text) - 1:
        current_char = text[char_index]
        next_char = text[char_index + 1]
        if current_char in '012345678':
            if ord(next_char) == ord(current_char) + 1:
                pair_count += 1
        char_index += 1

    return pair_count


# ALGORİTMA NASIL KURULUR?
# 1. Sayılacak şeyi belirle: Yan yana iki karakterden ilki bir rakam,
#    ikincisi de onun bir fazlası olmalı. 9'dan 0'a geçiş sayılmaz.
# 2. pair_count ve char_index değerlerini sıfırla. Her adımda char_index
#    ve char_index + 1 konumlarını birlikte incele.
# 3. Son karakterin sağ komşusu yoktur; bu yüzden döngü koşulunu
#    char_index < len(text) - 1 olarak kur.
# 4. İlk karakterin '012345678' içinde olduğunu doğrula. Ardından ord()
#    değerleri arasında tam bir fark varsa pair_count değerini artır.
# 5. İndeksi her adımda yalnızca bir artır; böylece örtüşen çiftler de
#    incelenir. Tarama sonunda sayacı döndür.
# Örnek: '123' içinde '12' ve '23' vardır; sonuç 2 olur.
# Boş veya tek karakterli metinde çift yoktur; sonuç 0 olur.

# DÖNGÜ ADIMLARINI İZLEME
# Tablolarda x -> y, tur başındaki değerden tur sonundaki değere
# geçişi gösterir. for değişkeni, o turda alınan elemandır.
#
# Çağrı: pattern_tracker('123')
# Başlangıç: pair_count=0, char_index=0; len(text)-1=2.
# Tur | char_index | current_char | next_char | ord farkı | pair_count
# 1   | 0 -> 1     | '1' (49)     | '2' (50)  | 1         | 0 -> 1
# 2   | 1 -> 2     | '2' (50)     | '3' (51)  | 1         | 1 -> 2
# Her turda current_char, '012345678' içinde bulunur.
# Sonraki koşul 2 < 2 yanlıştır; döngü biter. Dönüş: 2.
# İndeks yalnızca bir arttığı için ortadaki '2' iki çiftte de kullanılır.
