def anagram(first_text: str, second_text: str) -> bool:
    first_counts = {}
    second_counts = {}

    # Bosluklari atla; buyuk/kucuk harf farkini kaldir ve harfleri say.
    for char in first_text.lower():
        if char != ' ':
            if char not in first_counts:
                first_counts[char] = 0
            first_counts[char] += 1

    for char in second_text.lower():
        if char != ' ':
            if char not in second_counts:
                second_counts[char] = 0
            second_counts[char] += 1

    if first_counts == second_counts:
        return True
    return False


# ALGORİTMA NASIL KURULUR?
# 1. Harf sırasını değil, her karakterin kaç kez geçtiğini karşılaştır.
#    Tekrarları kaybetmemek için küme yerine sayaç sözlükleri kullan.
# 2. first_counts ve second_counts adında iki boş sözlük oluştur.
# 3. İlk metni küçük harfe çevirerek gez. Normal boşluk karakterini (' ')
#    atla. Diğer karakterleri ilk görüşte sıfırla başlat, sonra sayısını artır.
# 4. İkinci metin için aynı işlemi second_counts üzerinde uygula.
# 5. Sözlükler eşitse bütün karakterler aynı sayıda vardır: True döndür.
#    Eşit değilse False döndür. Küçük harfe çevirme ve boşlukları atlama
#    dışında noktalama gibi karakterler de sayılır.
# Örnek: 'A b a' ve 'baa' için iki sözlük de {'a': 2, 'b': 1} olur.
# İki boş metinde iki sözlük de boştur; sonuç True olur.

# DÖNGÜ ADIMLARINI İZLEME
# Tablolarda x -> y, tur başındaki değerden tur sonundaki değere
# geçişi gösterir. for değişkeni, o turda alınan elemandır.
#
# Çağrı: anagram('A b a', 'baa')
# Başlangıç: first_counts={}, second_counts={}.
# İlk döngü 'a b a' üzerinde çalışır:
# Tur | char | İşlem                       | first_counts (tur sonu)
# 1   | 'a'  | 'a' sayacı 0 yapılır, artar | {'a': 1}
# 2   | ' '  | Boşluk atlanır              | {'a': 1}
# 3   | 'b'  | 'b' sayacı 0 yapılır, artar | {'a': 1, 'b': 1}
# 4   | ' '  | Boşluk atlanır              | {'a': 1, 'b': 1}
# 5   | 'a'  | 'a' sayacı 1 -> 2           | {'a': 2, 'b': 1}
# Bu döngü boyunca second_counts={} kalır.
# İkinci döngü 'baa' üzerinde çalışır:
# Tur | char | İşlem                       | second_counts (tur sonu)
# 1   | 'b'  | 'b' sayacı 0 yapılır, artar | {'b': 1}
# 2   | 'a'  | 'a' sayacı 0 yapılır, artar | {'b': 1, 'a': 1}
# 3   | 'a'  | 'a' sayacı 1 -> 2           | {'b': 1, 'a': 2}
# Bu döngü boyunca first_counts={'a': 2, 'b': 1} kalır.
# Sözlüklerin yazılış sırası farklı olsa da anahtar ve değerleri eşittir.
# Dönüş: True.
