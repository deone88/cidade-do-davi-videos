# Bailou — reels de nostalgia com narração feminina (todo dia, 21h13)

Esta pasta é do **Bailou** (bailou.site). Não mexa no resto do repositório (é do Cidade do Davi).
Todo dia: **1 reel novo** de nostalgia, feito com cortes da gravação real do jogo (`kit/gameplay.mp4`) e narração feminina (ElevenLabs ou, sem créditos, Speko), publicado no Instagram **@audition.mobile** (reel + story) e na **Página do Facebook Bailou**.

## Contas e ferramentas (carregue com ToolSearch)
- Instagram: Windsor `execute_action`, connector `instagram`, account `17841455769055239`.
  - Reel: action `create_video_post`, params `{"video_url": URL, "caption": LEGENDA, "share_to_feed": true}`
  - Story: action `create_story`, params `{"video_url": URL}`
  - Ler posts: Windsor `get_data`, connector `instagram`, accounts `["17841455769055239"]`, fields `["date","timestamp","media_type","media_caption"]`, date_preset `last_3dT` (timestamp em UTC; São Paulo = UTC−3).
- Facebook: Windsor `execute_action`, connector `facebook_organic`, account `1500194763174643`, action `create_reel`, params `{"video_url": URL, "description": LEGENDA_FB}`.
- Voz: ElevenLabs `creative_generate_speech` com `voice_id` `ORgG8rwdAiMYRug8RJwR` (Ana Alice, feminina), `model_id` `eleven_v4`, `generations_count` 1. Créditos: `account_get_usage` (livre = character_limit − character_count).
- Voz plano B (quando a ElevenLabs não tem créditos, ver Passo 2): Speko `audio_synthesize` com a voz feminina brasileira Ana Paula (Cartesia):
  `{"text": NARRAÇÃO, "intent": {"language": "pt-BR", "optimizeFor": "accuracy"}, "voice": "1cf751f6-8749-43ab-98bd-230dd633abdb", "constraints": {"allowedProviders": {"tts": ["cartesia:sonic-3.5"]}}}`.
  Saldo: Speko `credits_balance_get` (`balanceUsd`). NUNCA pague nem recarregue a Speko (a ElevenLabs dentro da Speko pede recarga: não use).

## Passo 1 — já postou hoje?
1. `TZ=America/Sao_Paulo date +%F` = HOJE.
2. Se `bailou/historico.md` já tem linhas com a data de HOJE, não faça nada e termine ("já publicado hoje").
3. Leia os posts recentes; se já houver reel de HOJE (horário de São Paulo) com `#nostalgia` na legenda, também não faça nada.
   (O reel das 20h17 é de outra tarefa e não tem `#nostalgia`: ignore-o.)

## Passo 2 — voz do dia (créditos de voz são divididos com outros projetos)
Sempre **1 reel por dia** (para economizar a cota do Claude).
- livre ≥ 800 → narre com a ElevenLabs.
- livre < 800 → use a **Speko** (plano B): se `balanceUsd` ≥ 0,50 → narre com a voz da Speko (cada reel custa uns US$ 0,02).
  Só se a Speko também não tiver saldo, não publique; termine dizendo quantos créditos restam na ElevenLabs (voltam no dia 20) e o saldo da Speko.

## Passo 3 — roteiros (tema nostalgia)
Pegue o próximo tema da lista que ainda não aparecem em `historico.md` (quando todos já foram usados, recomece do 1, sempre com texto NOVO). Nunca repita frase de abertura, roteiro ou legenda do histórico.
1. Lan house lotada · 2. Horas montando o visual · 3. O rival do 1º lugar · 4. Voltar no tempo · 5. A tensão do Perfect pra não perder o combo · 6. Juntar a turma depois da aula · 7. Criar a sala e esperar os amigos entrarem · 8. O dedo que já sabe o caminho · 9. Antes: lan house. Agora: celular · 10. "Só mais uma" até tarde da noite · 11. Errar a última seta · 12. O pet que te acompanhava · 13. Sábado na lan · 14. "Você ainda lembra a sequência?" · 15. O cabelo e o look que eram moda · 16. O primeiro combo alto · 17. Ver seu nome no ranking · 18. Marca quem dançava com você · 19. A música que não saía da cabeça · 20. Escolher a sala certa

Cada roteiro: 5 a 7 frases, NARRAÇÃO TOTAL ENTRE 220 E 320 CARACTERES.
- Frase 1 = gatilho de curiosidade/nostalgia, até 8 palavras ("Quem aí lembra…", "Lembra quando…", "E se você pudesse…", "Todo mundo tinha…", "POV:…", "Antes x agora", "Você ainda…"). Varie a abertura em relação aos últimos dias do histórico.
- Última frase SEMPRE: fala "Entra na pista: bailou ponto site." (ou "Bora ver quem ainda tem ritmo? Bailou ponto site.") e tela "CTA".
- Escreva "bailou ponto site", nunca "bailou.site", na fala.
- Só afirme o que está em FATOS. Nunca cite outro jogo, marca ou artista (fale "jogo de dança de setas", "aquele jogo de dança da lan house").

FATOS (use só isto): jogo de dança de setas — aparecem setas, você repete a sequência e aperta BATIDA no ritmo; acertos dão Perfect e mantêm o combo. Joga no navegador (PC: setas do teclado + espaço), sem instalar. Android: APK em bailou.site. iPhone: bailou.site/jogar no Safari → Compartilhar → Adicionar à Tela de Início. Treino sem conta (não vale para o ranking). Conta, ranking ao vivo, níveis, modo 4K (4 setas), dificuldade Normal. Loja com cabelos, looks, emojis/chapéus e pets. Criar sala e escolher a música; sala para até 6 jogadores. Slogan: "Seu ritmo. Seu estilo. Sua conexão." / "Entre na pista."

## Passo 4 — cortes da gravação (`kit/gameplay.mp4`, segundos)
- 0,5–14 lobby (personagem com asas, JOGAR ONLINE / TREINO)
- 14–24 loja de cabelos · 24–32 looks/roupas · 32–40 emojis e chapéus · 40–47,8 pets
- 50–56 lobby / canais · 56–96 Dancing Hall e janela "Nova sala" (4K, Normal, 6 jogadores)
- 96,5–98,3 e 104–107 sala com pôr do sol no Rio (antes de começar)
- 107–125,5 começo da partida ("Prepare-se", primeiras setas)
- 129,4–156,5 partida: setas, GREAT (~142 e ~150), PERFECT (~147), combo subindo (combo 8 ~154)
- PROIBIDO: 98,4–103,9 (lista de músicas com nomes de artistas), 117,8–121,2 e 125,6–129,2 (popups do Windows), 47,8–50. O script já desvia, mas escolha bem.
Combine o corte com a frase (frase de visual → loja; de sala → 56–96; de Perfect/combo → 140–156; de lembrança → sala no Rio). Varie os cortes em relação aos últimos dias e comece o reel com partida ou sala no Rio.

## Passo 5 — narrar e montar (um reel por vez)
1. `creative_generate_speech` UMA vez com a narração inteira (todas as falas juntas, na ordem). Nunca repita a chamada para o mesmo texto (cobra de novo).
2. `sleep 30` no Bash e chame `creative_get_flow_run_status` (flow_id e session_ids que voltaram) para pegar a URL do MP3 em `media[0].url`; se ainda não estiver pronto, `sleep 20` e consulte de novo (até 4 vezes). Baixe com `curl -s -o /tmp/bailou/nN.mp3 "<url>"`.
3. Escreva `/tmp/bailou/rN.json`:
```json
{"narracao": "/tmp/bailou/nN.mp3", "saida": "/tmp/bailou/rN.mp4",
 "frases": [{"fala": "<fala 1 exatamente como narrada>", "tela": "<legenda com *destaque*>", "clip": 143.5}, ...,
            {"fala": "Entra na pista: bailou ponto site.", "tela": "CTA", "clip": 2.0}]}
```
   `tela` até ~9 palavras; 1 a 2 palavras em `*destaque*`; pontuação DENTRO dos asteriscos (`*tempo?*`).
   **Com a Speko (plano B)**, no lugar dos itens 1 e 2: `audio_synthesize` UMA vez por roteiro (mesma regra: nunca repita para o mesmo texto). O resultado é grande e vai para um arquivo; o áudio WAV vem salvo ao lado (`mcp-Speko-blob-….wav`) e também em `audio_base64` no JSON — copie/decodifique para `/tmp/bailou/nN.wav` e converta: `ffmpeg -y -i nN.wav -codec:a libmp3lame -b:a 192k nN.mp3`. Depois chame `audio_transcribe` com o `synthesis_id`, `language` `pt-BR` e `word_timestamps` true: confira se a fala saiu certa e use os `words` para preencher `"cortes"` (meio da pausa entre frases; dá para refinar com `silencedetect`).
4. `python3 bailou/kit/make_reel.py /tmp/bailou/rN.json` e abra (Read) o `rN_conferir.jpg`: legenda inteira e legível, nada de lista de músicas ou popup. Se precisar, corrija o JSON e rode de novo (não gasta crédito). Confira também se cada cena troca entre frases: se o script cortar no meio de uma frase, ponha `"cortes"` no JSON (meio da pausa entre frases, pelos `words` que o `creative_get_flow_run_status` devolve; ver `make_reel.py`).

## Passo 6 — hospedar
1. Copie os MP4 para `bailou/out/HOJE/rN.mp4`; apague as pastas de `bailou/out/` com mais de 3 dias.
2. Acrescente em `bailou/historico.md` uma linha por reel: `HOJE | rN | tema | frase de abertura`.
3. `git add -A bailou && git commit -m "Bailou: reels de HOJE" && git -c push.negotiate=true push origin main` (se rejeitar, `git pull --rebase origin main` e push de novo).
4. URL: `https://raw.githubusercontent.com/deone88/cidade-do-davi-videos/main/bailou/out/HOJE/rN.mp4`. Confira com `curl -sI` (200) antes de publicar.
5. Plano B de hospedagem (se o Instagram ou o Facebook recusar a URL duas vezes): Google Drive `create_file` com `base64Content` = `sha256:<sha256sum do arquivo>:<caminho absoluto>`, `contentMimeType` `video/mp4`, `disableConversionToGoogleType` true; depois `share_file` com `permissionId` `anyoneWithLink`, `role` `reader`; URL = `https://drive.usercontent.google.com/download?id=<ID>&export=download`.

## Passo 7 — publicar (para cada reel, na ordem)
1. Instagram reel (`create_video_post`); se falhar, `sleep 60` e tente de novo (até 3 vezes).
2. Story no Instagram com o mesmo vídeo (se falhar, mais 1 tentativa).
3. Reel na Página do Facebook (`create_reel`); se falhar, mais 1 tentativa; depois só relate.

Legenda do Instagram (máx. 2.200 caracteres):
```
<1ª linha = gancho de nostalgia + 1–2 emojis>

<2–3 linhas contando a lembrança e o que dá pra fazer no Bailou>

<1 chamada: marca/manda pro amigo, comenta, salva>
📲 bailou.site (link na bio)

🌎 En español:
<a mesma legenda em espanhol latino neutro, fiel, sem acrescentar nada>
📲 bailou.site (link en la bio)

#nostalgia #jogodedanca #ritmo #jogosonline #jogosandroid #bailou #juegodebaile #juegosandroid
```
No Facebook, troque as duas linhas "📲 bailou.site (link …)" por "📲 https://bailou.site" e use só `#nostalgia #jogodedanca #ritmo #bailou #juegodebaile`.

## Limites
Só @audition.mobile e a Página Bailou. No máximo 1 reel + 1 story no Instagram e 1 reel no Facebook por dia. Não comente, não responda, não apague nem edite posts, não crie anúncios, não gaste verba. Nunca use HeyGen. No repositório, mexa só em `bailou/`.

## Ao terminar
Uma linha por reel: tema e 1ª frase; ID no Instagram; ID do post no Facebook (ou o erro exato). Mais uma linha com os créditos de voz que sobraram (ElevenLabs e, se usou, saldo da Speko) e qual voz foi usada.
