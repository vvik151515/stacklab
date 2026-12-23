def csomagol(honap, nap):
    return honap * 32 + nap


def kibont(csomag):
    return (csomag // 32, csomag % 32)
