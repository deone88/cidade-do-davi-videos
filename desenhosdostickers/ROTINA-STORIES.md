# Stories diários de @desenhosdostickers
Objetivo: fazer quem assiste querer criar o próprio vídeo no KidsVideo (kidsvideo.chagass.dev) e responder ao Story.
Mexa só na pasta `desenhosdostickers/`. O resto do repositório é de outros projetos.

## 1. Já existe?
DIA = amanhã (São Paulo), formato AAAA-MM-DD. Se DIA já está em `historico-stories.md`, ou se o Metricool já tem STORY agendado para DIA (`getScheduledPosts`, brandId 7925602), termine.

## 2. Limite do Metricool (plano grátis: 20 publicações por mês, somando Reels e Stories)
Conte: linhas do histórico com "agendado" no mês de DIA + Reels agendados/publicados no mês (`getScheduledPosts` do mês e, se houver dados, `getAnalyticsDataByMetrics` com IGRE02/IGRE06).
- Total < 12: agende (passo 6).
- Total >= 12: NÃO agende (as vagas restantes são dos Reels). Faça o vídeo mesmo assim e entregue com SendUserFile para a Eduarda postar à mão com adesivo de link.

## 3. Roteiro novo (15 a 20 s, 230 a 330 caracteres, pt-BR falado)
Estrutura: gancho curto → exemplo de ideia engraçada "e se…" (NOVO, nunca repetido do histórico) → "escreve a ideia e a inteligência artificial faz o vídeo" → "São três vídeos grátis por dia." → "Entra no meu perfil: o link tá na bio." → "E responde aqui embaixo: <pergunta do dia>?"
- Varie o gancho e a pergunta (A ou B, complete a frase, qual você faria, manda sua ideia, quem da família viraria desenho…).
- Só afirme: escreve a ideia e a IA faz o vídeo; 3 vídeos grátis por dia; link na bio. Nunca prometa dinheiro, viralizar nem prazo.
- Humor leve. Sem marcas, pessoas reais, personagens conhecidos, política partidária, doença, sexo ou violência. Público pode ter criança.
- A voz não lê endereço de site. Evite "!" e frases de uma palavra só (a voz inventa ruído).

## 4. Voz (Speko)
`audio_synthesize` body `{"text": ..., "intent": {"language": "pt-BR"}, "voice": "pt-BR-Caio:MAI-Voice-2.1", "constraints": {"allowedProviders": {"tts": ["azure:MAI-Voice-2.1"]}}}`, uma frase por parágrafo. Se o saldo for menor que US$ 0,30, pare e relate; nunca recarregue.
Salve o WAV (ele fica em /tmp/claude-tool-results/) como `nar.wav`; `audio_transcribe` com synthesis_id, language pt-BR, word_timestamps true; e
`ffmpeg -hide_banner -i nar.wav -af silencedetect=noise=-35dB:d=0.15 -f null -`. Se a transcrição tiver palavra a mais, corte fora ou grave de novo (1 vez).

## 5. Vídeo
Pasta de trabalho em /tmp. Copie `kit/exemplos/story-ideia/*` e adapte (o exemplo é o Story de 24/12, com nar.wav + bio.wav; o normal é um WAV só):
- `voz.py`: `S` (WAVs e velocidade) e `L` = (id, fonte, início, fim, pausa antes, 'Palavra@tempo …'), tempos em segundos do WAV original; `_` junta palavras da mesma legenda.
- `cenas.js`: `FLASH`, `CC`, `CAPY` e `function draw(t)`. `k_('id', deslocamento)` = momento da fala. Desenhe uma cena NOVA para a ideia do dia; o resto pode ser reaproveitado. Funções prontas em `kit/base.js`: host, girl, vo_, dog, gato, man, mul, gente, palco, sala, sofa, rua, earth, celu, big, conf, think, bub, tx, rr, ci, pa, at, cam, rays, logoK. Leia a função antes de usar.
- `som.py`: música e efeitos por fala.
- `python3 KIT/montar.py quadros a.jpg <tempos>` e OLHE a folha: nada cortado, texto dentro da caixa, legenda sem cobrir o rosto. Corrija.
- `python3 KIT/montar.py video story.mp4`. Confira 1080x1920, h264 + aac, 15 a 25 s, volume médio entre -17 e -12 dB.
Faltando pacote: `pip install --break-system-packages playwright pillow numpy soundfile`.

## 6. Publicar
Copie para `story-DIA.mp4`, acrescente a linha no histórico, commit e `git push origin main`. Espere a URL `https://raw.githubusercontent.com/deone88/cidade-do-davi-videos/main/desenhosdostickers/story-DIA.mp4` dar 200.
Confira em `getBrandSettings` que o Instagram da marca 7925602 é `desenhosdostickers`; se não for, não publique e relate.
`createScheduledPost`: blogId 7925602, DIA às 12:00 São Paulo, `autoPublish` true, `providers` [{"network":"instagram"}], `instagramData` {"type":"STORY"}, sem texto.
Não apague nem altere outros posts, não comente e não responda ninguém.

## 7. Fim
Mande o MP4 com SendUserFile e 3 linhas: a ideia do dia, a pergunta e se foi agendado ou se é para postar à mão (com adesivo de link kidsvideo.chagass.dev). Sugira 1 enquete de 2 opções para ela colocar.
