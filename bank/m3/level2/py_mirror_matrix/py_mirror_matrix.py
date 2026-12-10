def mirror_matrix(matrix: list[list[int]]) -> list[list[int]]:
    mirrored_matrix = []
    for row in matrix:
        reversed_row = []
        column_index = len(row) - 1
        while column_index >= 0:
            reversed_row.append(row[column_index])
            column_index -= 1
        mirrored_matrix.append(reversed_row)

    return mirrored_matrix


# ALGORİTMA NASIL KURULUR?
# 1. İstenen dönüşümü ayır: Satırların sırası aynı kalacak, yalnızca her
#    satırdaki elemanların sırası tersine dönecek.
# 2. Sonucu saklamak için mirrored_matrix adında boş bir liste oluştur.
# 3. Her satır için ayrı bir reversed_row listesi oluştur. column_index
#    değerini o satırın son geçerli indeksi olan len(row) - 1 ile başlat.
# 4. İndeks sıfır veya daha büyükken elemanı yeni satıra ekle ve indeksi
#    bir azalt. Böylece satırı sağdan sola okumuş olursun.
# 5. Tamamlanan yeni satırı sonuç matrisine ekle; bütün satırlar bitince
#    matrisi döndür. Girişteki satırların içeriği değiştirilmez.
# Örnek: [[1, 2, 3], [4, 5]] -> [[3, 2, 1], [5, 4]].
# Boş satırda başlangıç indeksi -1 olur; döngü çalışmaz ve [] eklenir.

# DÖNGÜ ADIMLARINI İZLEME
# Tablolarda x -> y, tur başındaki değerden tur sonundaki değere
# geçişi gösterir. for değişkeni, o turda alınan elemandır.
#
# Çağrı: mirror_matrix([[1, 2, 3], [4, 5]])
# Başlangıç: mirrored_matrix=[]
# Dış tur 1: row=[1, 2, 3], reversed_row=[], column_index=2.
# İç tur | Okunan değer | column_index | reversed_row (tur sonu)
# 1      | row[2]=3     | 2 -> 1       | [3]
# 2      | row[1]=2     | 1 -> 0       | [3, 2]
# 3      | row[0]=1     | 0 -> -1      | [3, 2, 1]
# -1 >= 0 yanlış; iç döngü biter. mirrored_matrix=[[3, 2, 1]].
# Dış tur 2: row=[4, 5], reversed_row=[], column_index=1.
# İç tur | Okunan değer | column_index | reversed_row (tur sonu)
# 1      | row[1]=5     | 1 -> 0       | [5]
# 2      | row[0]=4     | 0 -> -1      | [5, 4]
# -1 >= 0 yanlış; iç döngü biter. mirrored_matrix=[[3, 2, 1], [5, 4]].
# Dönüş: [[3, 2, 1], [5, 4]].
