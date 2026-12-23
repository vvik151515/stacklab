def teljes(reszek):
    return round(sum(reszek), 1) == 1


print(teljes([0.5, 0.5]), teljes([0.25, 0.75]), teljes([0.3, 0.3]))

ellenpelda = [0.7, 0.2, 0.1]
print("az ellenpélda:", teljes(ellenpelda))
