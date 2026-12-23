def csomagol(honap, nap):
    return honap << 4 | nap


def kibont(csomag):
    return (csomag >> 4, csomag & 0b1111)
