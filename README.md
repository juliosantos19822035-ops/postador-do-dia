# Postador do Dia

Ferramenta própria para postar o conteúdo do dia nas redes sociais, sem pagar agendador.

## Como funciona

1. **De madrugada**, a Muse produz o conteúdo do dia (vídeo ou imagem + legenda).
2. **De manhã**, o Julio baixa cada postagem para uma pasta no PC dele, uma subpasta por post.
3. **Quando ele quiser**, ele aciona o programa e ele posta — **no máximo 4 postagens por dia em cada rede** (4 no YouTube, 4 no Instagram, 4 no TikTok, 4 no Facebook e 4 no X — não 4 no total).

## A pasta do dia

A pasta é `C:\postagens-do-dia\`. Dentro dela, uma subpasta por post:

```
C:\postagens-do-dia\
  post-01\
    video.mp4
    legenda.txt
    pronto.txt
  post-02\
    imagem.jpg
    legenda.txt
    pronto.txt
```

- `video.mp4` ou `imagem.jpg`: o arquivo do post.
- `legenda.txt`: o texto do post, exatamente como vai sair.
- `pronto.txt`: arquivo vazio, é o sinal verde — só posta o que tem esse arquivo.

## Teste seco (primeiro passo)

O arquivo `postador_dryrun.py` é o ensaio: ele lê a pasta e mostra na tela o que postaria, **sem postar nada**. Para rodar:

1. Instale o Python (grátis, no site oficial python.org) — uma vez só.
2. Crie a pasta `C:\postagens-do-dia\` e coloque dentro uma subpasta de exemplo com um vídeo e um `legenda.txt`.
3. Clique duas vezes no `postador_dryrun.py` e veja o que ele mostra.

Se o teste mostrar os posts certinhos, o passo 2 é ligar a primeira rede de verdade.

## Ordem das redes (do mais barato ao mais difícil)

1. **Instagram, YouTube e Página do Facebook** — grátis pela API oficial, para as contas dele, sem revisão.
2. **X** — a API oficial cobra US$ 0,20 por post com link (4 por dia dá uns US$ 24 por mês). Enquanto isso, a Muse continua postando no X pelo navegador, de graça.
3. **TikTok** — o mais difícil: exige uma auditoria de 2 a 6 semanas e pode negar um aplicativo feito só para uso pessoal.

## Regras

- Nada é postado sem estar na pasta com o arquivo `pronto.txt`.
- No máximo 4 postagens por dia em cada rede (4 no YouTube, 4 no Instagram, 4 no TikTok, 4 no Facebook e 4 no X — não 4 no total).
- As senhas e chaves das redes ficam só no PC, num arquivo local — **nunca** vão para este repositório.
- Os vídeos postados continuam com o selo de "conteúdo de IA" nas redes, como sempre.
