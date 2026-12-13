# Kindergarten 3 — Tradução PT-BR

Tradução para português do Brasil do jogo **Kindergarten 3** (Con Man Games, 2025).

> Tradução de fãs, sem fins lucrativos e sem vínculo com a Con Man Games, **feita por IA (Claude Code)**. Você precisa ter o jogo original na Steam; o instalador **não contém nem distribui os arquivos do jogo**: ele aplica patches na sua cópia.

## O que está traduzido

- Todas as conversas, e a Ms. Lovelett continua falando em rima.
- Tarefas, telas de morte, cartas Monstermon e créditos.
- As três fontes do jogo, com os acentos que faltavam.
- Do jeito do original: palavrão só onde o inglês tem, e o Nugget segue falando de si na terceira pessoa.

## Instalação (Windows)

1. Baixe o `Kindergarten3-PTBR-vX.Y.Z.zip` na aba **Releases** e extraia.
2. Feche o jogo.
3. Execute `Instalar-Kindergarten3-PTBR.exe` e escolha **1 — Instalar**. Leva poucos segundos.
4. Abra o jogo normalmente pela Steam.

O instalador encontra o jogo sozinho (biblioteca Steam); se não achar, ele pede a pasta que contém `Kindergarten3.exe`. Antes de mexer em qualquer arquivo, ele confere se o jogo é a versão para a qual a tradução foi feita.

**Desinstalar:** rode o instalador de novo e escolha **2 — Restaurar**, ou use *Propriedades > Arquivos instalados > Verificar integridade* na Steam.

### Aviso do Windows / antivírus

O `.exe` não é assinado digitalmente. O Windows SmartScreen pode mostrar "O Windows protegeu o computador": clique em **Mais informações > Executar assim mesmo**. Se preferir não rodar o `.exe`, use o código-fonte, que faz exatamente a mesma coisa e só usa a biblioteca padrão do Python.

## Rodando pelo código-fonte

Requer Python 3.11+ no Windows. Não precisa instalar nada além do Python.

```bash
python instalar.py                 # menu interativo
python instalar.py instalar --jogo "C:\Program Files (x86)\Steam\steamapps\common\Kindergarten 3"
python instalar.py restaurar
```

Para gerar o `.exe`: `compilar.bat`.

## Como funciona

A tradução muda 5 arquivos do jogo (`level1`, `level2`, `level3`, `sharedassets1.assets`, `sharedassets2.assets`). Em vez de distribuir esses arquivos, o repositório traz um patch para cada um em `dados/`: uma lista de trechos para copiar do arquivo original do jogador e os bytes novos. O instalador confere o SHA-1 do original, aplica o patch, confere o SHA-1 do resultado e só então grava. Os originais ficam em `_backup_ptbr`, dentro da pasta do jogo.

Os textos traduzidos estão em `traducao/`, para quem quiser revisar ou continuar o trabalho num fork. Para gerar patches novos: `python ferramentas-dev/gerar_patches.py <pasta_data_original> <pasta_data_traduzida>`.

## Se o jogo atualizar

Feita para a build `21043048` da Steam. Se o jogo for atualizado, o instalador avisa e não mexe em nada. Para baixar a versão compatível (precisa ter o jogo na sua conta), cole `steam://open/console` na barra do navegador e digite:

```
download_depot 2695570 2695571 8486506222689465568
```

Copie o que for baixado por cima da pasta do jogo e rode o instalador.

## Problemas conhecidos

- Ainda não foi jogada do começo ao fim com a tradução. Se achar texto cortado, sobrando ou estranho, [abra uma issue](https://github.com/kaua0f0m/kindergarten-3-ptbr/issues) dizendo onde foi.

## Créditos

- Criador: [kaua0f0m](https://kaua0f0m.github.io/kindergarten.html#quarta)
- Tradução: Claude Code, modelo de IA da Anthropic
- Jogo original: Con Man Games

Código do instalador: licença MIT (`LICENSE`). Textos traduzidos: CC BY-NC 4.0 (`LICENSE-TRADUCAO.txt`).
