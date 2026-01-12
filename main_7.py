def matin(suz):
    result = {}
    for char in suz:
        if char in result:
            result[char] += 1
        else:
            result[char] = 1
    return result

suz = 'w3resource'
print(matin(suz))
