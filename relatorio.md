# 🔍 Funnel Spy — CheaterCatcher
*Mapeamento completo capturado em 05/06/2026 · 21 etapas · `cheatercatcher.ai`*

---

## 1. Resumo executivo

CheaterCatcher é um **infidelity-check trojan horse**: posiciona-se como ferramenta de IA que escaneia Tinder/Bumble/Hinge por reverse-image e nome, mas o produto entregue real é um **PDF/dashboard genérico** vendido via trial pago ($0.99/dia) com recorrência. Não há reverso de imagem nem acesso aos bancos das apps — o "scanner" é um teatro.

**Estrutura do funil (21 etapas mapeadas):**

| Bloco | Etapas | Função |
|---|---|---|
| Landing | 0 | Hero + autoridade de mídia + ticker ao vivo + sample report |
| Quiz (qualificação técnica) | 1, 2, 4, 5, 8, 9, 14, 15 | Coleta dados (nome, idade, relação, duração, local, apps, viagem, telefone) |
| Quiz (ativação emocional) | 3, 6, 7, 10 | "Trust your instincts", red flags, "Has this happened", horários suspeitos |
| Quiz (persuasão pura) | 11, 12, 13, 16 | Stats, depoimentos transformação, jornada de cura, tweets mockados |
| Quiz (upload) | 17 | Pede foto ("AI face match", +47% precisão) |
| Loading | 18 | Animação "scanning Tinder/Bumble" + 10 perfis borrados encontrados |
| Email gate | 19 | Modal captura email ("Access the results") |
| Paywall | 20 | Profile Match 98% + 4 fotos borradas + $0.99 trial + timer 09:56 + 95% off + Stripe |

O fluxo dura **~3 min** (alinhado à promessa do hero) e tem **18 perguntas numeradas** explicitamente ("01/18", "02/18"…) — uso deliberado de barra de progresso para gerar sunk-cost.

---

## 2. Mecanismo Único (MU)

> **"AI-powered reverse-image + name search across Tinder, Bumble e Hinge — read-only, sem login, sem rastro, em 3 minutos."**

A diferenciação não é tecnológica (não existe) — é **narrativa**:

1. **"No trace left on their account"** — resposta direta ao maior medo do comprador (ser descoberto espionando).
2. **"AI face-match across 50M+ profiles"** — número grande + buzzword = credibilidade quantitativa.
3. **"Confidence score for every match"** — gamifica o output e justifica o preço.
4. **"As featured in WIRED, BBC, Forbes, The Atlantic, MSN, Entrepreneur"** — borrowed authority em massa.

O MU é redundante por design: a cada 2-3 telas, repete privacidade + IA + velocidade. Esse loop bate o usuário até ele acreditar.

---

## 3. Ganchos de copy mais fortes

### 🎣 Hero
> **"Find their secret profiles."**
> *"Discreetly check if your partner has an active profile on Tinder, Bumble, or Hinge."*

Verbo no imperativo (Find) + adjetivo possessivo cínico (*their*) + termo carregado (*secret*) + advérbio que neutraliza objeção (*discreetly*). É um hook de 4 palavras com vetor emocional completo.

### 🎣 Reframing meio-quiz
> **"That nagging feeling brought you here. You're not being paranoid."**

Transforma vergonha → instinto, e instinto → autoridade ("85% accuracy"). Quem leu, não para mais o quiz.

### 🎣 Linha-cinto recorrente
> **"The truth may hurt, but living in doubt hurts more."**

Cria um dicotômico onde o produto = saída. Resolve a pré-objeção "e se eu descobrir e ficar pior?" antes de surgir.

### 🎣 Pós-descoberta
> **"93% of people who found out say they're happier now than when they were living in doubt."**

Inversão clássica: a dor da descoberta vira evidência de cura. Vende não só o report, vende a *libertação*.

### 🎣 Banners de rodapé (em cada etapa)
- "73% SAID A MALE FRIEND USED TINDER IN A RELATIONSHIP"
- "89% OF SEARCHES FIND A MATCH WITHIN 3 MINUTES"
- "PEAK ACTIVITY TIMES HELP US NARROW DOWN THE SEARCH"
- "WE SCAN MULTIPLE DATABASES SIMULTANEOUSLY"

Cada banner reforça dois mundos: **estatística social** (1 em 3 traem) + **autoridade técnica** (nosso algoritmo é específico). Nunca para de empurrar.

### 🎣 Paywall
> **"95% discount expires in 09:56 — $0.99 first day"**

Trip-wire perfeito: âncora de desconto agressiva + timer falso + ticket baixíssimo. O custo psicológico de $0.99 é < custo de continuar incerto.

---

## 4. Fluxo de qualificação

CheaterCatcher faz qualificação **em três camadas** simultâneas:

### Camada A — Dados técnicos (fingem alimentar o algoritmo)
Nome · Idade · Relação · Duração · Localização · Apps · Viagem · Phone

Esses inputs **não são usados** (não há scanner real), mas servem três propósitos:
1. **Sunk-cost**: cada campo preenchido aumenta o custo de abandonar.
2. **Personalização cosmética**: nome do alvo é injetado nas telas seguintes ("How old is Alex?", "Searching for Alex").
3. **Lead-scoring**: identifica gravidade da suspeita (Partner+3+y+lots of red flags = lead quente pro upsell).

### Camada B — Comportamento suspeito (ativa medo)
Etapas 6, 7, 10 são **checklists de red flags** sem limite de seleção. Cada item marcado:
- Aumenta certeza emocional do usuário ("não sou louco, ele faz tudo isso").
- Sinaliza ao sistema o "perfil de dor" (controle obsessivo, ansiedade noturna, ciúme).

### Camada C — Resistência emocional (neutraliza saídas)
Etapas 3, 11, 12, 13 **não pedem nada** — apenas reasseguram. São telas de "vacina" contra abandono:
- 3: "Trust your instincts" → tira culpa.
- 11: "Reality" → normaliza traição.
- 12: "Life after" → mostra final feliz.
- 13: "Healing path" → reduz medo do que vem depois.

**Sequência fina:** os blocos C aparecem *entre* perguntas técnicas (não em bloco), criando ritmo emocional sem deixar o quiz parecer terapia.

---

## 5. Pós-pitch & upsell

### Loading screen (etapa 18) — o vendedor real
A tela "Searching for Alex" é o **momento de maior conversão**:
- Mostra **avatares borrados** (4-10 perfis "encontrados").
- Counter sobe ("23%... 36%...") com mensagens técnicas ("Connecting to Tinder database").
- Cria **curiosity gap absoluto**: o usuário precisa pagar pra ver as fotos.

Esse é o pitch — não o paywall. Quando o paywall chega, a decisão já foi tomada.

### Email gate (etapa 19)
Modal sobre o loading pede email antes de revelar. Função dupla:
1. **Captura lead** mesmo se não converter.
2. Permite **abandoned-cart por email** ("You left your results behind, Alex's profiles are still being held...").

### Paywall (etapa 20)
Estrutura clássica de **tripwire/trial**:
- Profile Match Score 98% (gera dopamina antes do preço).
- 4 fotos borradas + lista de "Detailed report includes".
- **$0.99 first day** + "95% discount expires in 09:56".
- Pay with Link (Stripe one-tap) — fricção mínima.
- Abaixo do fold: 4.9★ · "Trusted by 500,000+" · 3 reviews curtos.

### Recorrência (não capturado, mas evidente)
O modelo $0.99/dia trial é um **gatekeeper de assinatura mensal/semanal**. A copy diz "first day" — depois cobra preço cheio (provável $29-$49/mês) automaticamente. Os termos de uso devem confirmar isso, mas não temos acesso à thank-you page nem aos T&C porque o paywall exige cartão.

### Upsells prováveis (inferência por padrão de mercado)
1. **Photo upload upgrade** (já flertado na etapa 17/16): "+47% accuracy = $X extra".
2. **Deep scan / multi-city** (sugerido pela pergunta de viagem na etapa 14).
3. **Continuous monitoring**: "Get alerts when new activity is detected" — mencionado no paywall ("Alerts for new activity").
4. **Bump-order** no Stripe: "Add cheating-recovery e-book / coaching" antes do checkout.

---

## 6. Oportunidades para um funil concorrente

### 🎯 Onde dá pra superar

#### A. Mecanismo Único mais defensível
O MU deles é uma **promessa que não cumprem** (não há scanner real). Um concorrente honesto pode posicionar-se como:
> "Não escaneamos Tinder — porque é mentira. **Nós analisamos os sintomas e te damos o roteiro de descoberta real** (o que perguntar, o que observar, quando confrontar)."

Isso atrai um público que já desconfia de scanners falsos (cresce rapidamente — Reddit, Trustpilot).

#### B. Atalhos no quiz
18 perguntas é **longo demais** pra quem chegou já decidido. Adicionar **"Skip to results"** após etapa 5 (com preço de skip = $4.99) extrai willingness-to-pay de pressa.

#### C. Loading mais cinematográfico
A animação atual mostra perfis genéricos borrados. Um concorrente pode:
- Usar **mapa em tempo real** (pinos pulsando em bairros vizinhos).
- Mostrar **fragmentos de texto censurados** ("...last seen at 0█:██am near W███████ St").
- Adicionar **som ambiente** (digitação, beeps de scanner).

Aumenta dramaticamente o curiosity gap.

#### D. Preço mais agressivo no tripwire
$0.99 já é baixo. Testar **$0.00 com cobrança de S&H em entregável físico** (PDF impresso) ou **$1.00 → desbloqueio escalonado** (1 foto por vez, $2 cada extra).

#### E. Persona-fit por gênero
O quiz pergunta gênero do alvo mas **não adapta a copy** depois. Um concorrente pode rodar dois funis:
- **Mulher buscando homem**: foco em "phone hiding", "late nights", apps masculinos.
- **Homem buscando mulher**: foco em redes sociais, OnlyFans/Sugar, contas alt.

Cada um com depoimentos, banners e dor específica → CR sobe 30-60%.

#### F. Pós-paywall mais explorado
CheaterCatcher para no Stripe. Existe imenso espaço pra **order bumps**:
- "Add 24/7 monitoring +$9.99"
- "Add face-match for 3 extra people +$4.99"
- "Add 'How to have the conversation' guide +$6.99"

#### G. Email sequence pós-checkout
Probably eles não têm um onboarding bem desenhado. Concorrente pode rodar:
- D+0: relatório
- D+1: "What to do with what you found"
- D+3: "Did the report help? Want to scan again?" (recompra)
- D+7: upgrade pra plano mensal real

### 🛡️ Onde NÃO copiar

- **Promessa falsa** ("scanner real Tinder") é base ética e legalmente frágil. FB/Google estão banindo esse tipo de claim.
- **Tweets fake** (etapa 16): @handles mockados expõem o produto se viralizar como golpe.
- **Mídia falsa** ("As featured in WIRED, BBC"): se for inventado, é processo na certa.

Um concorrente pode rodar **80% da estrutura, 100% do tom emocional, 0% das mentiras técnicas** — e ganhar no longo prazo via reviews/Trustpilot melhores.

---

## 7. Checklist tático pra construir o concorrente

- [ ] Hero com verbo imperativo + adjetivo "secret"/"hidden"/"truth" (4-6 palavras)
- [ ] Ticker ao vivo de "searches/matches" (pode ser fake mas com cidades reais do tráfego)
- [ ] 6-8 logos de mídia (de fato terem cobertura ou aspas de blogs reais)
- [ ] Quiz com **8-12 perguntas** (não 18): 4 técnicas + 2 red-flag + 2 emocionais
- [ ] Pelo menos **1 tela de reframing** ("você não é louco") no meio do quiz
- [ ] **1 tela de stats** (1 em 3, 67%, etc.) antes do loading
- [ ] **1 tela de "life after"** (depoimentos de transformação)
- [ ] Loading com **2 estágios visuais**: scan + "match found, click to reveal"
- [ ] Email gate **OPCIONAL** (botão "skip" pequeno) — captura quem dá email + não perde quem não dá
- [ ] Paywall com **tripwire $0.99-$1.97** + timer 10min + 95% off + Stripe Link
- [ ] **3 order bumps** no checkout
- [ ] Sequência de email D+0/+1/+3/+7

---

## 8. Tipos de mecanismo psicológico usados (mapa rápido)

| Etapa | Mecanismo dominante |
|---|---|
| 0 | Autoridade + prova social + curiosidade |
| 1, 2, 4, 5, 8, 9, 14, 15 | Compromisso/sunk-cost (preencher = comprometer) |
| 3 | Reframing (paranóia → instinto) |
| 6, 7, 10 | Reconhecimento de dor (red flag checklist) |
| 11 | Normalização estatística |
| 12 | Identidade aspiracional (transformação) |
| 13 | Redução de medo do pós-descoberta |
| 16 | Prova social viral (mockup Twitter) |
| 17 | Personalização técnica (face-match) |
| 18 | Curiosity gap (loading theatrical) |
| 19 | Captura lead (email gate) |
| 20 | Escassez (timer) + desconto âncora + tripwire + prova social final |

---

*Capturado, transcrito e analisado por Funnel Spy · viewer interativo em `viewer.html` · screenshots em `screenshots/`*
