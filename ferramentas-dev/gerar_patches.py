"""Gera dados/*.patch e dados/manifesto.json a partir dos arquivos originais e dos traduzidos.
Uso: python ferramentas-dev/gerar_patches.py <pasta_data_original> <pasta_data_traduzida>"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kgpt import delta

ARQS = ["level1", "level2", "level3", "sharedassets1.assets", "sharedassets2.assets"]
orig, trad = sys.argv[1], sys.argv[2]
saida = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dados")
man = {}
for rel in ARQS:
    a = open(os.path.join(orig, *rel.split("/")), "rb").read()
    b = open(os.path.join(trad, *rel.split("/")), "rb").read()
    p = delta.gerar(a, b)
    assert delta.aplicar(a, p) == b
    nome = rel.replace("/", "_") + ".patch"
    open(os.path.join(saida, nome), "wb").write(p)
    man[rel] = {"patch": nome, "original": delta.sha1(a), "traduzido": delta.sha1(b)}
    print(f"{rel:30} {len(a):>9} -> {len(b):>9}  patch {len(p):>8} bytes")
json.dump(man, open(os.path.join(saida, "manifesto.json"), "w", encoding="utf-8"), indent=1)
