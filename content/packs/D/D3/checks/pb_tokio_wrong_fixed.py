from datetime import datetime, timedelta


def meghivo(kezdet, zona):
    return (kezdet + timedelta(hours=8)).strftime("%Y-%m-%d %H:%M")
