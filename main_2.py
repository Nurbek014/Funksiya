def remove_duplicates(lst):
    result = []
    for i in lst:
        if i not in result:
            result += [i]
    return result


data = [[10, 20], [40], [30, 56, 25], [10, 20], [33], [40]]
print(remove_duplicates(data))
