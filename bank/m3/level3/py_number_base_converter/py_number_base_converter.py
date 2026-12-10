def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'

    # Once tabanlari ve giris metnini dogrula.
    if type(from_base) is not int:
        return 'ERROR'
    if type(to_base) is not int:
        return 'ERROR'
    if from_base < 2 or from_base > 36:
        return 'ERROR'
    if to_base < 2 or to_base > 36:
        return 'ERROR'
    if not isinstance(number, str):
        return 'ERROR'
    if len(number) == 0:
        return 'ERROR'

    # Soldan saga: onceki degeri tabanla carp, yeni basamagi ekle.
    decimal_value = 0
    for char in number.upper():
        digit_value = digits.find(char)
        if digit_value == -1:
            return 'ERROR'
        if digit_value >= from_base:
            return 'ERROR'
        decimal_value = decimal_value * from_base + digit_value

    if decimal_value == 0:
        return '0'

    # Hedef tabana bolumden kalanlar, sagdan sola basamaklari verir.
    converted_number = ''
    while decimal_value > 0:
        remainder = decimal_value % to_base
        converted_number = digits[remainder] + converted_number
        decimal_value = decimal_value // to_base

    return converted_number


# ALGORİTMA NASIL KURULUR?
# 1. Dönüşümü iki aşamaya böl: Önce sayının değerini hesapla, sonra bu
#    değeri hedef tabandaki basamaklarla yaz. digits, basamak değerlerini
#    gösterir: '0' indeks 0, 'A' indeks 10, 'Z' indeks 35.
# 2. Tabanların int ve 2..36 arasında, number değerinin boş olmayan bir
#    str olduğunu doğrula. Geçersiz girişte 'ERROR' döndür.
# 3. decimal_value değerini sıfırla. Metni büyük harfe çevirerek gez;
#    her karakterin digits içindeki indeksini bul. Yoksa veya kaynak
#    tabana eşit/büyükse o basamak geçersizdir: 'ERROR' döndür.
# 4. Her basamakta decimal_value = decimal_value * from_base + digit_value
#    işlemini yap. Çarpma önceki basamakları bir basamak sola taşır.
# 5. Değer sıfırsa doğrudan '0' döndür; aksi halde bölme döngüsü hiç çalışmaz.
# 6. Değeri to_base ile böl. Kalan, en sağdaki basamağı verir; digits ile
#    karaktere çevirip sonucun BAŞINA ekle. Tam bölümü yeni değer olarak al.
# 7. Bölüm sıfır olana kadar tekrarla ve oluşan metni döndür.
# Örnek: '1010' (taban 2) okunurken değerler 1, 2, 5, 10 olur.
# 10'u taban 16'ya böldüğünde kalan 10, bölüm 0 olur; sonuç 'A'.

# DÖNGÜ ADIMLARINI İZLEME
# Tablolarda x -> y, tur başındaki değerden tur sonundaki değere
# geçişi gösterir. for değişkeni, o turda alınan elemandır.
#
# Çağrı: number_base_converter('1010', 2, 16)
# Sabitler: from_base=2, to_base=16, digits='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'.
# Giriş kontrolleri geçer. Başlangıç: decimal_value=0.
# İlk döngü: for char in number.upper()
# Tur | char | digit_value | decimal_value hesabı | decimal_value (son)
# 1   | '1'  | 1           | 0 * 2 + 1            | 1
# 2   | '0'  | 0           | 1 * 2 + 0            | 2
# 3   | '1'  | 1           | 2 * 2 + 1            | 5
# 4   | '0'  | 0           | 5 * 2 + 0            | 10
# İkinci döngü başlangıcı: decimal_value=10, converted_number=''.
# Tur | remainder       | converted_number | decimal_value
# 1   | 10 % 16 = 10    | '' -> 'A'        | 10 -> 0
# 0 > 0 yanlış; döngü biter. Dönüş: 'A'.
#
# Birden fazla bölme turu için: number_base_converter('255', 10, 16)
# Başlangıç: decimal_value=0; from_base=10, to_base=16.
# İlk döngü:
# Tur | char | digit_value | decimal_value hesabı | decimal_value (son)
# 1   | '2'  | 2           | 0 * 10 + 2           | 2
# 2   | '5'  | 5           | 2 * 10 + 5           | 25
# 3   | '5'  | 5           | 25 * 10 + 5          | 255
# İkinci döngü başlangıcı: converted_number=''.
# Tur | remainder       | converted_number | decimal_value
# 1   | 255 % 16 = 15   | '' -> 'F'        | 255 -> 15
# 2   | 15 % 16 = 15    | 'F' -> 'FF'      | 15 -> 0
# 0 > 0 yanlış; döngü biter. Dönüş: 'FF'.
