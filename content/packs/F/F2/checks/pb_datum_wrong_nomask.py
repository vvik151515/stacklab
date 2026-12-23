def csomagol(honap, nap):
    return honap << 5 | nap


def kibont(csomag):
    return (csomag >> 5, csomag)
