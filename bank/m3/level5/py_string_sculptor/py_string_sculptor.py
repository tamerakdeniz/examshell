def string_sculptor(text: str) -> str:
    result = ''
    use_uppercase = False
    for char in text:
        if char.isalpha():
            if use_uppercase:
                result += char.upper()
                use_uppercase = False
            else:
                result += char.lower()
                use_uppercase = True
        else:
            # Harf olmayan karakterler sirayi degistirmez.
            result += char

    return result


# ALGORİTMA NASIL KURULUR?
# 1. Sıradaki harfin küçük mü büyük mü yazılacağını hatırlaman gerekir.
#    Bunun için use_uppercase adlı bir bool kullan; ilk harf küçük
#    olacağı için başlangıç değeri False olsun.
# 2. Sonucu boş metinle başlat ve girişteki karakterleri sırayla gez.
# 3. Karakter harfse use_uppercase değerine bak. True ise büyük harfe
#    çevirip ekle ve bayrağı False yap. False ise küçük harfe çevirip
#    ekle ve bayrağı True yap. Böylece yalnızca harflerde sıra değişir.
# 4. Karakter harf değilse aynen ekle ve bayrağa dokunma.
# 5. Bütün karakterler işlenince sonucu döndür.
# Örnek: 'ab1cd' için a küçük, b büyük, 1 aynı, c küçük, d büyük yazılır:
# sonuç 'aB1cD'. Boş metinde sonuç yine boş metindir.

# DÖNGÜ ADIMLARINI İZLEME
# Tablolarda x -> y, tur başındaki değerden tur sonundaki değere
# geçişi gösterir. for değişkeni, o turda alınan elemandır.
#
# Çağrı: string_sculptor('ab1cd')
# Başlangıç: result='', use_uppercase=False.
# Tur | char | Harf mi? | use_uppercase   | Eklenen | result (tur sonu)
# 1   | 'a'  | True     | False -> True   | 'a'     | 'a'
# 2   | 'b'  | True     | True -> False   | 'B'     | 'aB'
# 3   | '1'  | False    | False -> False  | '1'     | 'aB1'
# 4   | 'c'  | True     | False -> True   | 'c'     | 'aB1c'
# 5   | 'd'  | True     | True -> False   | 'D'     | 'aB1cD'
# Dönüş: 'aB1cD'. 3. turda bayrak değişmediği için c küçük yazılır.
