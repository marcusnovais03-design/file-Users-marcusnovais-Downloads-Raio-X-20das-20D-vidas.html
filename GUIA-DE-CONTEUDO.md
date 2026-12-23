# Guia de conteúdo do Marcus (carrosséis e Reels)

Linha editorial a seguir em todo roteiro novo, a partir da referência de posicionamento enviada em 30/11/2026.

## 1. Tradução estratégica de percepção: leitura + tradução + tensão

1. **Leitura:** começar por algo que **já está acontecendo**. Comportamento real, mudança silenciosa, incômodo recorrente ou contradição do mercado. Se o contexto precisa de muita explicação, o tema está errado.
2. **Tradução:** não descrever o fato. **Interpretar o que ele significa** para o dinheiro, a empresa ou a família de quem lê.
3. **Tensão:** mostrar o conflito, o risco ou a contradição que a maioria não está vendo.
4. **Âncora:** só no final, ancorar no Marcus. Sem vender. Deixar implícito que ele **enxerga isso antes**.

Quando encaixa, o conteúdo deixa de ser conteúdo e vira **lente**: não disputa atenção, define como os outros enxergam o mercado.

## 2. Não venda a dor, venda a perspectiva

- Expor o **raciocínio profissional**, as **convicções**, o que o Marcus **questiona no mercado** e a **forma particular** dele de entender um problema.
- O objetivo é construir **preferência**: a pessoa quer ser atendida porque concorda com a forma de pensar, confia no julgamento e acredita na abordagem.
- Evitar tom de alarme ("você está perdendo dinheiro!") e de catálogo de produto.

## Como aplicar nos carrosséis

| Slide | Papel |
|---|---|
| Capa | O fato que já está acontecendo, dito de forma que provoque ("Todo mundo comemorou X. Pouca gente percebeu Y.") |
| 2 | Leitura: o dado ou comportamento, curto, sem precisar explicar muito |
| 3 a 4 | Tradução: o que isso significa na prática para quem lê |
| 5 | Tensão: a contradição, o risco ou a pergunta que incomoda |
| Último | Âncora: a visão do Marcus ("É assim que eu olho para isso…"), CTA leve, sem empurrar produto |

**Checklist antes de entregar um roteiro:**
- [ ] Começa por algo real e atual, entendido em uma frase?
- [ ] Interpreta em vez de só descrever?
- [ ] Tem uma tensão clara?
- [ ] O final mostra o jeito de pensar do Marcus, sem vender?
- [ ] Alguém que discorda ainda sai pensando diferente?

O padrão visual é o "NOVO PADRÃO VISUAL" do `banco-de-imagens/README.md` (foto escurecida em todos os slides, letra branca, destaque amarelo sem faixa preta). Montserrat branco + laranja só em Reels de frase estática.

**Regra fixa (15/12/2026):** todo carrossel, Reels ou stories entregue vem **sempre com legenda com SEO** (`legenda.md` na pasta), sem precisar pedir.

## Modelo visual padrão de carrossel (fixo desde 23/12/2026)

Todo carrossel novo segue este modelo. Base pronta para copiar: `carrossel-consorcio-v2/` (slides.html, fonts/, shot.cjs).

- **Formato:** 1080x1350.
- **Fundo:** foto do Marcus em todos os slides, com tratamento de filme: sépia leve, saturação baixa, contraste suave, escurecida, com grão por cima.
  - Slides com foto nítida: texto embaixo, sem cobrir o rosto, com degradê escuro na base. Varie o enquadramento entre os slides.
  - Slides com gráfico ou texto longo: a mesma foto desfocada (blur forte) como fundo.
- **Tipografia:**
  - Título: Inter Display, negrito (700), letras juntas (letter-spacing -0,045em), cor creme `#efe6d7`.
  - Frase de destaque: Instrument Serif itálico (arquivos em `fonts/`).
  - Texto de apoio: Inter normal, creme.
- **Cor de destaque:** amarelo dourado `#ebc254`, o mesmo tom em tudo (texto, números, gráficos). Nada de vermelho, laranja ou terracota.
- **Alinhamento:** capa e último slide (CTA) alinhados à esquerda, embaixo. Slides com tópicos também à esquerda. Os demais podem ser centralizados.
- **Tópicos:** sempre numerados (01, 02, 03) em Instrument Serif itálico amarelo, texto em Inter 500 creme, com linhas finas separando os itens, como num índice de revista.
- **Gráficos:** sempre que houver número. Barras verticais em creme translúcido, com a barra de destaque em amarelo sólido. Rosca (donut) para percentuais, com o arco em amarelo.
- **Elementos fixos:** numeração em pílula no canto superior direito (1/7) e assinatura pequena centralizada embaixo: "Marcus Novais · Planejador Financeiro, CFP®".
- **Capa:** título em negrito creme e, embaixo, a frase de impacto em itálico amarelo.
- **CTA:** a última linha em itálico, com a parte final em amarelo.
- Fonte dos dados só em nota pequena, nunca em destaque.

## Vídeo com texto por cima (fixo desde 23/12/2026)

Quando o Marcus pedir um vídeo com legenda/texto por cima (base: `reels-desafio-casal/`):
- Monte o texto no mesmo modelo visual do carrossel (creme, itálico Instrument Serif, amarelo `#ebc254`, tópicos numerados), em PNG transparente 1080x1920 (`overlay.html` + `shot.cjs`), com camada escura suave por trás para garantir leitura.
- Título bem grande e chamativo (ex.: chamada em amarelo ~54px e título ~170px).
- Margem lateral de segurança: texto a pelo menos 130px da borda esquerda e 120px da direita (o Reels corta as bordas).
- Aplique sobre o vídeo dele com ffmpeg, em 1080x1920, mantendo o áudio original. O MP4 deve ter só uma trilha de vídeo e uma de áudio (`-map "[o]" -map 0:a`); confira com ffprobe antes de enviar.
- Entregue sempre o vídeo MP4 final como anexo (nome legível, ex.: `Reels-tema.mp4`), mais a capa e a legenda com SEO. Não entregue só a imagem.
- Não colocar nota de "simulação" no vídeo se ele não pedir.
