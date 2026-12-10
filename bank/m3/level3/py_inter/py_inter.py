def inter(first_text: str, second_text: str) -> str:
    common_characters = ''
    for char in first_text:
        if char in second_text:
            if char not in common_characters:
                common_characters += char

    return common_characters


# ALGORİTMA NASIL KURULUR?
# 1. Üç koşulu ayır: Karakter iki metinde de bulunmalı, sonuçta bir kez
#    görünmeli ve ilk metindeki karşılaşılma sırası korunmalı.
# 2. Bu sırayı korumak için first_text üzerinde soldan sağa ilerle.
#    common_characters değişkenini boş metin olarak başlat.
# 3. Her char için önce second_text içinde bulunup bulunmadığını kontrol et.
#    Bulunmuyorsa bu karakter ortak değildir; ekleme.
# 4. Ortaksa sonuçta daha önce bulunup bulunmadığını kontrol et.
#    Henüz eklenmediyse common_characters sonuna ekle.
# 5. Tarama bittiğinde biriktirilen metni döndür.
# Örnek: 'banana' ve 'band' için b, a, n eklenir; sonraki a ve n
# tekrar olduğu için atlanır. Sonuç 'ban'; boş ilk metinde sonuç '' olur.

# DÖNGÜ ADIMLARINI İZLEME
# Tablolarda x -> y, tur başındaki değerden tur sonundaki değere
# geçişi gösterir. for değişkeni, o turda alınan elemandır.
#
# Çağrı: inter('banana', 'band')
# Başlangıç: common_characters=''; second_text='band' sabit kalır.
# Tur | char | second_text içinde mi? | Sonuçta zaten var mı? | common_characters
# 1   | 'b'  | True                   | False                 | 'b'
# 2   | 'a'  | True                   | False                 | 'ba'
# 3   | 'n'  | True                   | False                 | 'ban'
# 4   | 'a'  | True                   | True                  | 'ban'
# 5   | 'n'  | True                   | True                  | 'ban'
# 6   | 'a'  | True                   | True                  | 'ban'
# Dönüş: 'ban'. Son sütun her turun sonundaki birikmiş metindir.
