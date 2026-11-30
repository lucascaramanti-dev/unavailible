# Caderno de Quadra

App de treino de basquete (registro, evolução, treinos guiados com voz).

- **Link no Claude (dados na nuvem):** https://claude.ai/artifact/DnsEnpGpAvq2sw6CHcdx3Y
- **App instalável (GitHub Pages, dados no aparelho):** https://lucascaramanti-dev.github.io/unavailible/basquete/
- **Branch:** `claude/basketball-tracking-app-m7u8ha` (Pages publica a raiz desta branch)

## Arquivos

| Arquivo | O que é |
|---|---|
| `app.html` | O app inteiro (HTML + CSS + JS, sem `<head>`). É o que se publica no Claude. |
| `build.py` | Gera `index.html` (versão PWA) e `sw.js` a partir de `app.html`. Rodar depois de cada mudança: `python3 basquete/build.py` |
| `index.html`, `sw.js` | Gerados. Não editar à mão. |
| `manifest.webmanifest`, `icon-*.png` | Ícone e manifesto do app instalável. |
| `clipes/*.mp4` | Vídeos curtos (loops) dos exercícios do Drible 1, cortados do vídeo do treino. |

## Como publicar uma mudança

1. Editar `app.html`.
2. `python3 basquete/build.py`
3. Publicar `basquete/app.html` no artifact acima (com os `clipes/` como arquivos, se mudarem).
4. Commit e push na branch.

## Dados

- No Claude: banco do artifact, coleções `treinos` e `sessoes`.
  - Treino de arremessos: `{nome, tipo:"arremessos", meta, posicoes:[{id, nome, tentativas}]}`
  - Treino por tempo: `{nome, tipo:"tempo", meta, movimentos:[nome], alvos:{nome:segundos}, dicas:{nome:frase falada}, video}`
  - Sessão: `{treinoId, tipo, data:"AAAA-MM-DD", criadoEm, nota, resultados|itens, acertos/tentativas|total}`
- No app instalado: `localStorage` (`caderno-quadra.v1`). Na primeira abertura cria Treino 60 e Drible 1, 2, 3.
- Em Treinos há "Copiar meus dados" / "Importar dados colados" para levar dados de um para o outro.

## Treinos atuais

- **Treino 60** (doc `treino50`): perto canto 12, perto 45° 12 (cotovelo do garrafão), perto linha 6, longe canto 12, longe 45° 12, longe linha 6. Meta 30.
  Perto = parado, foco no molde. Longe = autopasse e arremesso entrando com a bola; nos lados, 3 por dentro e 3 por fora; na linha, 3 pela esquerda e 3 pela direita.
- **Drible 1** (vídeo 94RuZbZvxOE, a partir de 1:50): mão direita 30, mão esquerda 30, crossover curto 30, crossover aberto 30, descanso: tesoura em pé 20, tesoura 35, por trás das costas 60, in and out + crossover 60.
- **Drible 2** (sYSq_p6PkiU, a partir de 2:33): curtinho D/E, joelho D/E, drible alto, barreira D/E, combinado D/E — 30 s cada.
- **Drible 3** (Ujk2cMG1yfk, a partir de 3:07): círculo D/E, V frontal D/E, V lateral D/E, in and out perna D/E, combo D/E — 30 s cada.

## Funções principais

- Treino guiado por tempo: título grande, cronômetro no meio, vídeo do exercício embaixo; troca sozinho, fala o nome e a dica (voz do aparelho, configurável em Treinos → Voz do treinador).
- Treino de arremessos guiado: mostra a posição na quadra; no app instalado reconhece a fala "fiz 4 de 12" (e "voltar"); no Claude, botões de 0 a N.
- "Ver como fazer": cards de tutorial (quadra com posições; vídeos no Drible 1; desenhos simples no Drible 2 e 3).

## Pendências / ideias

- GIFs reais para Drible 2 e Drible 3 (mandar em .zip; viram `clipes/*.mp4` em `clipeDe()`).
- Reconhecimento de voz só funciona no app instalado (o Claude bloqueia o microfone dentro da página).
