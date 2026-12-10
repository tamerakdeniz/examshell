def whisper_cipher(text: str, shift: int) -> str:
    encrypted_text = ''
    for char in text:
        if 'A' <= char <= 'Z':
            alphabet_start = ord('A')
        elif 'a' <= char <= 'z':
            alphabet_start = ord('a')
        else:
            encrypted_text += char
            continue

        # Harfi 0..25 araligina getir; kaydir ve alfabeye geri don.
        letter_index = ord(char) - alphabet_start
        shifted_index = (letter_index + shift) % 26
        encrypted_char = chr(alphabet_start + shifted_index)
        encrypted_text += encrypted_char

    return encrypted_text


# ALGORİTMA NASIL KURULUR?
# 1. Harfi alfabede bir konuma dönüştür, bu konumu kaydır, sonra tekrar
#    harfe dönüştür. Büyük ve küçük harfleri ayrı alfabeler olarak düşün.
# 2. Metni sırayla gez. 'A'..'Z' için alphabet_start=ord('A'), 'a'..'z'
#    için alphabet_start=ord('a') seç. Diğer karakterleri aynen ekleyip
#    continue ile sonraki karaktere geç; yalnızca ASCII harfler kaydırılır.
# 3. ord(char) - alphabet_start işlemiyle harfi 0..25 aralığına getir.
#    Böylece A/a için 0, B/b için 1, Z/z için 25 elde edersin.
# 4. shift değerini ekleyip 26 ile mod al. Mod, alfabenin sonunu aşınca
#    başa dönmeyi sağlar; Python'da negatif kaydırmada da 0..25 değeri verir.
# 5. Yeni konuma alphabet_start ekle, chr() ile karaktere çevir ve
#    encrypted_text sonuna ekle. Tarama bitince sonucu döndür.
# Örnek: 'Zz!' ve shift=1 için 25+1 mod 26 = 0 olur; sonuç 'Aa!'.
# 'a' ve shift=-1 için (-1) % 26 = 25 olur; sonuç 'z'.

# DÖNGÜ ADIMLARINI İZLEME
# Tablolarda x -> y, tur başındaki değerden tur sonundaki değere
# geçişi gösterir. for değişkeni, o turda alınan elemandır.
#
# Çağrı: whisper_cipher('Zz!', 1)
# Başlangıç: encrypted_text='', shift=1.
# Tur | char | alphabet_start | letter_index | shifted_index | encrypted_char
# 1   | 'Z'  | 65             | 90-65=25     | (25+1)%26=0   | 'A'
# 2   | 'z'  | 97             | 122-97=25    | (25+1)%26=0   | 'a'
# 3   | '!'  | hesaplanmaz    | hesaplanmaz  | hesaplanmaz   | hesaplanmaz
# Tur sonları: 1 -> encrypted_text='A', 2 -> 'Aa', 3 -> 'Aa!'.
# 3. turda '!' aynen eklenir ve continue çalışır. alphabet_start=97,
# letter_index=25, shifted_index=0, encrypted_char='a' olarak önceki
#  turdan kalır; bu değerler o turda kullanılmaz. Dönüş: 'Aa!'.
#
# Negatif kaydırma: whisper_cipher('a', -1)
# Başlangıç: encrypted_text='', shift=-1.
# Tur | char | alphabet_start | letter_index | shifted_index | encrypted_char
# 1   | 'a'  | 97             | 97-97=0      | (0-1)%26=25   | 'z'
# Tur sonunda encrypted_text='z'. Dönüş: 'z'.
