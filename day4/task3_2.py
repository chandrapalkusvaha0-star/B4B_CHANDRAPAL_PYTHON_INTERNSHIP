def get_item(lst, index):
    try:
        return lst[index]
    except IndexError:
        return None

data = [10, 20, 30]
print(get_item(data, 1)) # 20
print(get_item(data, 5)) # None