def string_permutation_checker(first_text: str, second_text: str) -> bool:
    if len(first_text) != len(second_text):
        return False

    remaining_counts = {}
    for char in first_text:
        if char not in remaining_counts:
            remaining_counts[char] = 0
        remaining_counts[char] += 1

    # Ikinci metindeki her karakter icin bir eslesmeyi tuket.
    for char in second_text:
        if char not in remaining_counts:
            return False
        if remaining_counts[char] == 0:
            return False
        remaining_counts[char] -= 1

    return True


# ALGORİTMA NASIL KURULUR?
# 1. Permütasyon için iki metindeki bütün karakterlerin sayıları eşit
#    olmalı. Bu soruda büyük/küçük harf, boşluk ve noktalama da önemlidir.
# 2. Uzunluklar farklıysa aynı karakter sayılarına sahip olamazlar;
#    hemen False döndür.
# 3. İlk metindeki karakterleri remaining_counts sözlüğünde say.
#    Yeni karaktere sıfır değeri ver, sonra sayısını bir artır.
# 4. İkinci metni gez. Karakter sözlükte yoksa veya kalan sayısı sıfırsa
#    eşleşecek karakter yoktur; False döndür. Varsa sayısını bir azalt.
# 5. Tarama bittiyse True döndür: Uzunluklar eşit olduğundan ilk metindeki
#    bütün karakterler tam olarak tüketilmiş olur.
# Örnek: 'aab' için {'a': 2, 'b': 1} oluşur. 'aba' okunurken sayılar
# azalarak sıfırlanır. 'abb' okunursa son b için kalan sayı 0 olduğundan
# False döner. İki boş metin için sonuç True olur.

# DÖNGÜ ADIMLARINI İZLEME
# Tablolarda x -> y, tur başındaki değerden tur sonundaki değere
# geçişi gösterir. for değişkeni, o turda alınan elemandır.
#
# Çağrı: string_permutation_checker('aab', 'aba')
# Uzunluklar 3 ve 3: İlk kontrol geçer. Başlangıç: remaining_counts={}.
# İlk döngü (sayma):
# Tur | char | remaining_counts (tur sonu)
# 1   | 'a'  | {'a': 1}
# 2   | 'a'  | {'a': 2}
# 3   | 'b'  | {'a': 2, 'b': 1}
# İkinci döngü (eşleşmeleri tüketme):
# Tur | char | Önceki sayı | remaining_counts (tur sonu)
# 1   | 'a'  | 2           | {'a': 1, 'b': 1}
# 2   | 'b'  | 1           | {'a': 1, 'b': 0}
# 3   | 'a'  | 1           | {'a': 0, 'b': 0}
# Her turda karakter sözlükte vardır ve azaltmadan önce sayısı pozitiftir.
# Dönüş: True.
#
# Erken bitiş: string_permutation_checker('aab', 'abb')
# İlk sayma döngüsü yine yukarıdaki üç turu yapar.
# İkinci döngü:
# Tur | char | Önceki sayı | remaining_counts / karar
# 1   | 'a'  | 2           | {'a': 1, 'b': 1}
# 2   | 'b'  | 1           | {'a': 1, 'b': 0}
# 3   | 'b'  | 0           | Sayı azalmaz; return False çalışır.
