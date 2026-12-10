def shadow_merge(first_list: list[int], second_list: list[int]) -> list[int]:
    merged_list = []
    first_index = 0
    second_index = 0

    # Iki liste sirali: her adimda ondeki kucuk elemani al.
    while first_index < len(first_list) and second_index < len(second_list):
        if first_list[first_index] <= second_list[second_index]:
            merged_list.append(first_list[first_index])
            first_index += 1
        else:
            merged_list.append(second_list[second_index])
            second_index += 1

    # Bir liste bittiginde digerinin kalan elemanlarini ekle.
    while first_index < len(first_list):
        merged_list.append(first_list[first_index])
        first_index += 1
    while second_index < len(second_list):
        merged_list.append(second_list[second_index])
        second_index += 1

    return merged_list


# ALGORİTMA NASIL KURULUR?
# 1. Verilen iki listenin zaten sıralı olmasını kullan: Henüz alınmamış
#    en küçük eleman, bu listelerden birinin sıradaki elemanıdır.
# 2. merged_list listesini boş, first_index ve second_index değerlerini
#    sıfır başlat. Her indeks kendi listesindeki sıradaki elemanı göstersin.
# 3. İki listede de eleman varken sıradaki değerleri karşılaştır.
#    İlk değer küçük veya eşitse ilk listeden, değilse ikinciden ekle.
# 4. Yalnızca eleman aldığın listenin indeksini artır. Böylece her eleman
#    bir kez alınır ve sonuç her adımda sıralı kalır.
# 5. Bir liste bitince karşılaştırma durur. Diğer listenin kalan kısmı
#    zaten sıralı olduğu için kalan elemanları sırayla ekle ve sonucu döndür.
# Örnek: [1, 4] ve [2, 3] için önce 1, sonra 2, sonra 3 seçilir;
# ikinci liste bitince 4 eklenir. Sonuç [1, 2, 3, 4] olur.
# Listelerden biri boşsa diğerinin elemanları yeni listeye aktarılır.

# DÖNGÜ ADIMLARINI İZLEME
# Tablolarda x -> y, tur başındaki değerden tur sonundaki değere
# geçişi gösterir. for değişkeni, o turda alınan elemandır.
#
# Çağrı: shadow_merge([1, 4], [2, 3])
# Başlangıç: merged_list=[], first_index=0, second_index=0.
# İlk while: İki listede de eleman varken karşılaştır.
# Tur | Karşılaştırma | Seçilen | first_index | second_index | merged_list
# 1   | 1 <= 2: True  | 1       | 0 -> 1      | 0 -> 0       | [1]
# 2   | 4 <= 2: False | 2       | 1 -> 1      | 0 -> 1       | [1, 2]
# 3   | 4 <= 3: False | 3       | 1 -> 1      | 1 -> 2       | [1, 2, 3]
# second_index=2, len(second_list)=2; ilk while biter.
# İkinci while: İlk listenin kalan elemanlarını ekle.
# Tur | Okunan değer    | first_index | second_index | merged_list
# 1   | first_list[1]=4 | 1 -> 2      | 2            | [1, 2, 3, 4]
# first_index=2, len(first_list)=2; ikinci while biter.
# Üçüncü while: second_index < len(second_list), yani 2 < 2 yanlıştır.
# Bu döngü sıfır tur çalışır. Dönüş: [1, 2, 3, 4].
