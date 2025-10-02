# hamming74.py
# Implementación de Hamming (7,4) con paridad par

def hamming74_encode(bits4):
    """
    Codifica 4 bits [d3,d2,d1,d0] en 7 bits [P1,P2,d3,P4,d2,d1,d0]
    """
    assert len(bits4) == 4 and all(b in (0,1) for b in bits4)
    d3, d2, d1, d0 = bits4

    # bits de paridad
    P1 = d3 ^ d1 ^ d0        # cubre posiciones 1,3,5,7
    P2 = d3 ^ d2 ^ d0        # cubre posiciones 2,3,6,7
    P4 = d2 ^ d1 ^ d0        # cubre posiciones 4,5,6,7

    return [P1, P2, d3, P4, d2, d1, d0]


def hamming74_decode(code7):
    """
    Decodifica 7 bits [P1,P2,d3,P4,d2,d1,d0]
    Retorna: (data4, syndrome, corrected, codeword_corr)
    """
    assert len(code7) == 7 and all(b in (0,1) for b in code7)
    c = code7[:]

    # Síndromes
    s1 = c[0] ^ c[2] ^ c[4] ^ c[6]
    s2 = c[1] ^ c[2] ^ c[5] ^ c[6]
    s4 = c[3] ^ c[4] ^ c[5] ^ c[6]

    syndrome = s1 + (s2 << 1) + (s4 << 2)   # 0..7
    corrected = False

    if syndrome != 0:     # hay error
        pos = syndrome - 1
        c[pos] ^= 1       # corrige el bit
        corrected = True

    # Recuperar los 4 bits de datos
    data4 = [c[2], c[4], c[5], c[6]]

    return data4, syndrome, corrected, c
