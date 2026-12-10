def cryptic_sorter(strings: list[str]) -> list[str]:
    sorted_strings = []

    # Her metni, daha once siralanmis bolumde uygun yere yerlestir.
    for current_string in strings:
        insert_index = len(sorted_strings)
        current_lowercase = current_string.lower()

        while insert_index > 0:
            previous_string = sorted_strings[insert_index - 1]
            previous_lowercase = previous_string.lower()
            should_move_left = False

            if len(current_string) < len(previous_string):
                should_move_left = True
            elif len(current_string) == len(previous_string):
                if current_lowercase < previous_lowercase:
                    should_move_left = True

            # Kucuk harfe cevrilmis metinler esitse sesli harf sayilari
            # da esittir. Yerlerini degistirmemek giris sirasini korur.
            if not should_move_left:
                break
            insert_index -= 1

        sorted_strings.insert(insert_index, current_string)

    return sorted_strings


# ALGORİTMA NASIL KURULUR?
# 1. Öncelikleri belirle: Önce kısa metin, uzunluklar eşitse küçük harfe
#    çevrilmiş metni sözlük sırasında önce gelen metin öne geçmeli.
# 2. sorted() ve sort() yasak olduğu için eklemeli sıralama kullan:
#    sorted_strings her adımın sonunda işlenmiş metinleri sıralı tutsun.
# 3. Yeni metin için insert_index değerini listenin sonuna koy. Soldaki
#    komşuyla karşılaştırarak doğru ekleme yerini geriye doğru ara.
# 4. Yeni metin daha kısaysa sola ilerle. Uzunluklar eşitse küçük harfli
#    biçimleri karşılaştır; yeni metin önce geliyorsa yine sola ilerle.
# 5. Sola ilerlemek gerekmiyorsa dur ve insert() ile o konuma ekle.
#    Eşit metinlerde durmak, girişteki sıralarının korunmasını sağlar.
# 6. Küçük harfli biçimleri eşitse sesli harf sayıları da eşittir;
#    bu nedenle üçüncü ölçüt için ayrıca sayaç tutmak gerekmez.
# Örnek: ['dog', 'a', 'Cat'] -> ['dog'] -> ['a', 'dog']
#        -> ['a', 'Cat', 'dog']. Boş girişte sonuç boş listedir.

# DÖNGÜ ADIMLARINI İZLEME
# Tablolarda x -> y, tur başındaki değerden tur sonundaki değere
# geçişi gösterir. for değişkeni, o turda alınan elemandır.
#
# Çağrı: cryptic_sorter(['dog', 'a', 'Cat'])
# Başlangıç: sorted_strings=[]
# Dış for döngüsü ve her turun içindeki while adımları:
# Dış tur 1: current_string='dog', current_lowercase='dog', insert_index=0.
#   while koşulu 0 > 0 yanlıştır; iç döngü hiç çalışmaz.
#   insert(0, 'dog') sonrası sorted_strings=['dog'].
# Dış tur 2: current_string='a', current_lowercase='a', insert_index=1.
#   İç tur | previous_string | previous_lowercase | should_move_left | insert_index
#   1      | 'dog'           | 'dog'              | True             | 1 -> 0
#   len('a') < len('dog') olduğu için sola gidilir. 0 > 0 yanlış; while biter.
#   insert(0, 'a') sonrası sorted_strings=['a', 'dog'].
# Dış tur 3: current_string='Cat', current_lowercase='cat', insert_index=2.
#   İç tur | previous_string | previous_lowercase | should_move_left | insert_index
#   1      | 'dog'           | 'dog'              | True             | 2 -> 1
#   2      | 'a'             | 'a'                | False            | 1 -> 1
#   İlk iç turda uzunluklar eşit ve 'cat' < 'dog'; sola gidilir.
#   İkinci iç turda 'Cat', 'a' önüne geçmez; break çalışır, indeks azalmaz.
#   insert(1, 'Cat') sonrası sorted_strings=['a', 'Cat', 'dog'].
# Dönüş: ['a', 'Cat', 'dog'].
