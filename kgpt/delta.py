"""Formato de patch simples, só com a biblioteca padrão.

Um patch é uma lista de operações sobre o arquivo original do jogo:
  C (copiar)  -> trecho do original (posição, tamanho)
  I (inserir) -> bytes novos, que não existem no original (os textos traduzidos)
Assim o patch não carrega o arquivo do jogo: só diz o que copiar dele e o que é novo.
"""
import hashlib
import struct
import zlib

B = 32  # tamanho dos blocos do original usados para achar trechos iguais


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def _igual_ate(a, i, b, j):
    """Quantos bytes seguidos são iguais em a[i:] e b[j:] (compara em pedaços para ir rápido)."""
    n, passo = 0, 1 << 16
    lim = min(len(a) - i, len(b) - j)
    while passo:
        while n + passo <= lim and a[i + n:i + n + passo] == b[j + n:j + n + passo]:
            n += passo
        passo >>= 1
    return n


def gerar(velho, novo):
    idx = {}
    for j in range(0, len(velho) - B + 1, B):
        idx.setdefault(velho[j:j + B], j)
    ops, lit, i = [], bytearray(), 0
    prox = -1
    while i < len(novo):
        j = None
        if 0 <= prox < len(velho) and novo[i:i + B] == velho[prox:prox + B] and len(novo) - i >= B:
            j = prox
        elif len(novo) - i >= B:
            j = idx.get(novo[i:i + B])
        if j is None:
            lit.append(novo[i]); i += 1; continue
        # volta para trás enquanto os bytes literais pendentes também batem
        t = 0
        while t < len(lit) and j - t - 1 >= 0 and lit[len(lit) - t - 1] == velho[j - t - 1]:
            t += 1
        if t:
            del lit[len(lit) - t:]; i -= t; j -= t
        k = _igual_ate(novo, i, velho, j)
        if lit:
            ops.append(b"I" + struct.pack("<I", len(lit)) + bytes(lit)); lit = bytearray()
        ops.append(b"C" + struct.pack("<II", j, k))
        i += k; prox = j + k
    if lit:
        ops.append(b"I" + struct.pack("<I", len(lit)) + bytes(lit))
    return zlib.compress(b"".join(ops), 9)


def aplicar(velho, patch):
    d, out, p = zlib.decompress(patch), bytearray(), 0
    while p < len(d):
        op = d[p:p + 1]; p += 1
        if op == b"C":
            j, k = struct.unpack_from("<II", d, p); p += 8
            out += velho[j:j + k]
        elif op == b"I":
            (k,) = struct.unpack_from("<I", d, p); p += 4
            out += d[p:p + k]; p += k
        else:
            raise ValueError("patch corrompido")
    return bytes(out)
