prices = {"apple": 1200, "pear": 300}


def taxed(item):
    return prices[item] * 110 // 100


print(taxed("apple"))
try:
    print(taxed("melon"))
except KeyError:
    print("not found")
