def twist_sequence(numbers: list[int], positions: int) -> list[int]:
    if len(numbers) == 0:
        return []

    rotation_count = positions % len(numbers)
    split_index = len(numbers) - rotation_count
    rotated_numbers = []

    # Sondaki bolumu basa tasi, sonra bastaki bolumu ekle.
    source_index = split_index
    while source_index < len(numbers):
        rotated_numbers.append(numbers[source_index])
        source_index += 1

    source_index = 0
    while source_index < split_index:
        rotated_numbers.append(numbers[source_index])
        source_index += 1

    return rotated_numbers


# ALGORİTMA NASIL KURULUR?
# 1. Sağa döndürmenin anlamını düşün: Sondaki belirli sayıda eleman öne
#    taşınır; iki bölümün kendi içindeki sırası değişmez.
# 2. Liste boşsa [] döndür. Böylece uzunluğa göre mod alırken sıfıra
#    bölme hatası oluşmasını da önlemiş olursun.
# 3. rotation_count = positions % len(numbers) ile tam turları çıkar.
#    Örneğin 5 elemanlı listede 7 adım, 2 adımla aynı sonucu verir.
# 4. split_index = len(numbers) - rotation_count ile taşınacak son
#    bölümün başlangıcını bul ve boş sonuç listesi oluştur.
# 5. Önce split_index konumundan sona kadar olan elemanları ekle.
#    Sonra başlangıçtan split_index konumuna kadar olan elemanları ekle.
# 6. Yeni listeyi döndür. rotation_count sıfırsa ilk döngü çalışmaz,
#    ikinci döngü bütün listeyi aynı sırayla kopyalar.
# Örnek: [1, 2, 3, 4, 5], 2 için split_index=3 olur. Önce [4, 5],
# sonra [1, 2, 3] eklenir; sonuç [4, 5, 1, 2, 3] olur.

# DÖNGÜ ADIMLARINI İZLEME
# Tablolarda x -> y, tur başındaki değerden tur sonundaki değere
# geçişi gösterir. for değişkeni, o turda alınan elemandır.
#
# Çağrı: twist_sequence([1, 2, 3, 4, 5], 2)
# Başlangıç: rotation_count=2 % 5=2, split_index=5-2=3,
# rotated_numbers=[], source_index=3. numbers ve positions değişmez.
# İlk while (son bölümü ekle):
# Tur | Okunan değer | source_index | rotated_numbers (tur sonu)
# 1   | numbers[3]=4 | 3 -> 4       | [4]
# 2   | numbers[4]=5 | 4 -> 5       | [4, 5]
# 5 < 5 yanlış; ilk while biter. source_index yeniden 0 yapılır.
# İkinci while (baş bölümü ekle):
# Tur | Okunan değer | source_index | rotated_numbers (tur sonu)
# 1   | numbers[0]=1 | 0 -> 1       | [4, 5, 1]
# 2   | numbers[1]=2 | 1 -> 2       | [4, 5, 1, 2]
# 3   | numbers[2]=3 | 2 -> 3       | [4, 5, 1, 2, 3]
# 3 < 3 yanlış; ikinci while biter. Dönüş: [4, 5, 1, 2, 3].
