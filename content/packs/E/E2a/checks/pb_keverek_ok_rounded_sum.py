def teljes(reszek):
    return round(sum(reszek), 2) == 1


print(teljes([0.5, 0.5]), teljes([0.25, 0.75]), teljes([0.3, 0.3]))

ellenpelda = [0.1] * 10
print("az ellenpélda:", teljes(ellenpelda))
