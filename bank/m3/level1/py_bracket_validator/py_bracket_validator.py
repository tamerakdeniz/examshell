def bracket_validator(text: str) -> bool:
    opening_brackets = []
    matching_opening = {')': '(', ']': '[', '}': '{'}

    for char in text:
        if char in '([{':
            opening_brackets.append(char)
        elif char in ')]}':
            if len(opening_brackets) == 0:
                return False

            last_opening = opening_brackets.pop()
            if last_opening != matching_opening[char]:
                return False

    if len(opening_brackets) != 0:
        return False
    return True


# ALGORİTMA NASIL KURULUR?
# 1. Sorunu tanımla: Her kapanış, henüz kapanmamış en son açılışla eşleşmeli.
#    Bu yüzden son girenin ilk çıktığı bir yığın (stack) kullan.
# 2. opening_brackets listesini boş başlat. matching_opening sözlüğüne her
#    kapanışın beklediği açılışı yaz: ')' için '(', ']' için '[', '}' için '{'.
# 3. Metni soldan sağa gez. Açılış gördüğünde yığının sonuna ekle.
# 4. Kapanış gördüğünde yığın boşsa eşleşecek açılış yoktur: False döndür.
#    Boş değilse pop() ile son açılışı al; beklenen tür değilse False döndür.
# 5. Parantez olmayan karakterleri atla. Tarama bitince yığın boşsa True,
#    doluysa kapanmamış açılışlar bulunduğu için False döndür.
# Örnek: '([])' için yığın sırasıyla ['('], ['(', '['], ['('], [] olur.
# Boş metinde yığın boş kalır; sonuç True olur.

# DÖNGÜ ADIMLARINI İZLEME
# Tablolarda x -> y, tur başındaki değerden tur sonundaki değere
# geçişi gösterir. for değişkeni, o turda alınan elemandır.
#
# Çağrı: bracket_validator('([])')
# Başlangıç: opening_brackets=[]
# Sabit eşleştirme: matching_opening={')': '(', ']': '[', '}': '{'}
# for char in text:
# Tur | char | last_opening | opening_brackets (tur sonu)
# 1   | '('  | atanmadı     | ['(']
# 2   | '['  | atanmadı     | ['(', '[']
# 3   | ']'  | '['          | ['(']
# 4   | ')'  | '('          | []
# 3. turda pop() '[' değerini çıkarır; matching_opening[']'] de '[' olur.
# 4. turda pop() '(' değerini çıkarır; matching_opening[')'] de '(' olur.
# Döngü biter; yığın boş olduğu için dönüş: True.
