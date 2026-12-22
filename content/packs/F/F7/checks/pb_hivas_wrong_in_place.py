def dobogo(pontok):
    pontok.sort(reverse=True)
    return pontok[:3]


print(dobogo([71, 94, 88, 90, 65]))
