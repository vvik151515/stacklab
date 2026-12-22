def fenykep(n):
    return f"{n if n else 'No'} photo{'' if n == 1 else 's'}"


def felsorol(nevek):
    if len(nevek) >= 3:
        return f"{', '.join(nevek[:3])} and {len(nevek) - 3} more"
    if len(nevek) == 1:
        return nevek[0]
    return f"{', '.join(nevek[:-1])} and {nevek[-1]}"


def jelentes(masolt, kihagyott, hibas):
    mondatok = [f"{fenykep(masolt)} copied."]
    if kihagyott:
        mondatok.append(f"{fenykep(kihagyott)} skipped.")
    if hibas:
        mondatok.append(f"{fenykep(len(hibas))} failed: {felsorol(hibas)}.")
    return " ".join(mondatok)


print(jelentes(3, 0, []))
print(jelentes(0, 1, ["a.jpg", "b.jpg"]))
print(jelentes(12, 2, ["a.jpg", "b.jpg", "c.jpg", "d.jpg"]))
