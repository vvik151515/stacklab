def teljes(reszek):
    return sum(round(resz * 100) for resz in reszek) == 100


print(teljes([0.5, 0.5]), teljes([0.25, 0.75]), teljes([0.3, 0.3]))

ellenpelda = [0.33, 0.33, 0.33]
print("az ellenpélda:", teljes(ellenpelda))
