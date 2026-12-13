"""Aplica os patches da tradução nos arquivos do jogo, conferindo a versão antes."""
import json
import os

from . import delta
from .core import DATA, dados_dir
from .jogo import BUILD


def aplicar(bk, log=print):
    man = json.load(open(os.path.join(dados_dir(), "manifesto.json"), encoding="utf-8"))
    # confere tudo antes de mexer em qualquer arquivo
    fontes = {}
    for rel, m in man.items():
        r = DATA + "/" + rel
        atual = open(bk.atual(r), "rb").read()
        h = delta.sha1(atual)
        if h == m["original"]:
            fontes[rel] = atual
        elif os.path.isfile(os.path.join(bk.orig, *r.split("/"))) and delta.sha1(open(os.path.join(bk.orig, *r.split("/")), "rb").read()) == m["original"]:
            fontes[rel] = None   # já instalada antes: parte do backup
        elif h == m["traduzido"]:
            raise SystemExit("A tradução já está instalada, mas não achei o backup do original. Verifique a integridade dos arquivos na Steam e rode de novo.")
        else:
            raise SystemExit(f"O arquivo {rel} é de outra versão do jogo. Esta tradução foi feita para a build {BUILD} da Steam.")
    for i, (rel, m) in enumerate(man.items(), 1):
        r = DATA + "/" + rel
        velho = open(bk.original(r), "rb").read()
        novo = delta.aplicar(velho, open(os.path.join(dados_dir(), m["patch"]), "rb").read())
        if delta.sha1(novo) != m["traduzido"]:
            raise SystemExit(f"O patch de {rel} não bateu. Nada foi trocado neste arquivo.")
        with open(bk.atual(r), "wb") as f:
            f.write(novo)
        bk.registrar(r)
        log(f"  [{i}/{len(man)}] {rel}")
