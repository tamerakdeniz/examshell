def cryptic_sorter(strings):
    res = []
    for word in strings:
        pos = len(res)
        while pos > 0 and (len(word), word.lower()) < (len(res[pos-1]), res[pos-1].lower()):
            pos -= 1
        res.insert(pos,word)
    return res