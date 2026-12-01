limeric = """Xd døiix cxw ubkiixdwx aødd
ut fxdj ec s ibøffx hxjj ødd.
Cxd jxtcxj it: Dxø,
lø cs iåxaax wxz.
Wxj iaåxzzxj atd aårfxi fs Yødd.
Wøjj aewxehw xh: pxhejhkij
"""

ALFABET = "abcdefghijklmnopqrstuvwxyzæøå"

def caesar_decrypt() -> str:
    result = []
    for char in limeric:
        lower = char.lower()
        if lower in ALFABET:
            ny = ALFABET[(ALFABET.index(lower) - 19) % len(ALFABET)]
            result.append(ny.upper() if char.isupper() else ny)
        else:
            result.append(char)
    return "".join(result)