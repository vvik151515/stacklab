def ertesites(uj):
    if uj == 0:
        mennyi = "no"
    elif uj > 99:
        mennyi = "more than 99"
    else:
        mennyi = str(uj)
    return f"You have {mennyi} new messages."


for uj in [0, 1, 5, 99, 100]:
    print(ertesites(uj))
