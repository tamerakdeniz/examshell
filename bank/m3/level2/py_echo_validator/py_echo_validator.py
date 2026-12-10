def echo_validator(text: str) -> bool:
    letters = ''
    for char in text:
        if char.isalpha():
            letters += char.lower()

    if len(letters) == 0:
        return False

    # Bastaki ve sondaki harfleri karsilastirarak ortaya ilerle.
    left_index = 0
    right_index = len(letters) - 1
    while left_index < right_index:
        if letters[left_index] != letters[right_index]:
            return False
        left_index += 1
        right_index -= 1

    return True


# ALGORİTMA NASIL KURULUR?
# 1. Önce karşılaştırılacak veriyi hazırla: Yalnızca harfleri al, hepsini
#    küçük harfe çevir ve letters içinde biriktir.
# 2. Hiç harf kalmadıysa bu sorunun kuralına göre False döndür.
# 3. Palindromda baştaki ve sondaki harfler eşittir. Bu yüzden left_index
#    ilk harfi, right_index son harfi göstersin.
# 4. İki uçtaki harf farklıysa palindrom olamaz: Hemen False döndür.
#    Aynılarsa sol indeksi artır, sağ indeksi azalt ve karşılaştırmayı sürdür.
# 5. İndeksler buluştuğunda veya birbirini geçtiğinde bütün çiftler
#    eşleşmiştir; True döndür. Ortadaki tek harfi ayrıca sınamak gerekmez.
# Örnek: 'A, b a!' -> 'aba'; dıştaki a harfleri eşleşir, sonuç True.
# '123!' için harf kalmaz ve sonuç False olur.

# DÖNGÜ ADIMLARINI İZLEME
# Tablolarda x -> y, tur başındaki değerden tur sonundaki değere
# geçişi gösterir. for değişkeni, o turda alınan elemandır.
#
# Çağrı: echo_validator('A, b a!')
# Başlangıç: letters=''
# İlk döngü: for char in text
# Tur | char | char.isalpha() | letters (tur sonu)
# 1   | 'A'  | True           | 'a'
# 2   | ','  | False          | 'a'
# 3   | ' '  | False          | 'a'
# 4   | 'b'  | True           | 'ab'
# 5   | ' '  | False          | 'ab'
# 6   | 'a'  | True           | 'aba'
# 7   | '!'  | False          | 'aba'
# İkinci döngü başlangıcı: left_index=0, right_index=2.
# Tur | Karşılaştırma             | left_index | right_index
# 1   | letters[0] == letters[2]  | 0 -> 1     | 2 -> 1
#     | 'a' == 'a': True          |            |
# Sonraki koşul 1 < 1 yanlıştır; while biter. Dönüş: True.
