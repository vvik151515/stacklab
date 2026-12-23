def ar(ora):
    return [1800, 2000, 2400, 1500][(ora >= 12) + (ora >= 16) + (ora >= 18)]
