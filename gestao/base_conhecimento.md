# Blaze Burger — Base central de conhecimento

_Atualizado em 2026-12-15. Fonte: código em `blazeburger-main/` (servidor.js, index.html, painel.html, mesa.html, package.json). O que não está no código fica marcado como NÃO INFORMADO — não foi inventado._

## 1. Identidade empresarial

- **Nome atual:** Blaze Burger (nome anterior: GK Hamburgueria, confirmado pelo proprietário em 2026-12-15).
- **Slogan:** Na brasa, do jeito certo
- **Site público:** https://blazeburger.onrender.com
- **Painel administrativo:** https://blazeburger.onrender.com/painel (protegido por Basic Auth)
- **Repositório:** https://github.com/edilenemartins795-sudo/blazeburger
- **WhatsApp:** (99) 99129-2858 (número +55 99 99129-2858 no código)
- **Instagram:** @blazeburrguer — https://instagram.com/blazeburrguer (conta profissional, NÃO vinculada a Página do Facebook)
- **Modelo de negócio:** Delivery somente (sem ponto físico). Cozinha localizada em **Nova Açailândia II**, Açailândia-MA.
- **Cidade/região de atendimento:** Açailândia-MA (confirmado pelo proprietário em 2026-12-15). Bairros atendidos (lista fornecida pelo proprietário em 2026-12-15): Centro; Cikel; Vila Getat; Laranjeiras; Jardim Brasil; Boa Vista; Vila Tancredo; Jardim Bela Vista; Jardim América; Jardim de Alah; Jardim Glória I; Jardim Glória II; Jardim Glória III; Glória City; Vila Ipiranga; Vila Capeloza; Vila Maranhão; Vila Bom Jardim; Colina Park; Parque da Lagoa; Vila São Francisco; Vila Gastão Vieira; Vila Sarney Filho; Ouro Verde; Nova Açailândia I; Nova Açailândia II; Loteamento WR; Barra Azul; Porto Belo; Porto Seguro; Jacu; Parque das Nações; Parque Planalto; Brasil Novo; Vila Progresso; Vila Progresso II; Três Poderes; Residencial Tropical I; Residencial Tropical II; Cidade Jardins; Jardim Aulídia; Residencial Parque Jardins; Vila Flávio Dino; Vila Ildemar; Residencial Ana Júlia; Residencial Valle do Açaí; Monte Sinai; Vila Dr. Gilson
- **Horários exibidos:** Seg, Qua, Qui, Sex, Sáb e Dom — 19h às 23h30
- **Horário programado no servidor:** abre 19h, fecha 23h30; terça fechado; demais dias abertos. Fuso America/Sao_Paulo.
- **Público-alvo:** Todos os tipos e faixas etárias (informado pelo proprietário em 2026-12-15). Rationale: hambúrgueres são consumidos por públicos diversos.
- **Objetivo de marketing principal:** Que o nome "Blaze Burger" seja conhecido na região de Açailândia-MA (reconhecimento de marca / awareness).
- **Canais de marketing principais confirmados:** Instagram e WhatsApp

## 2. Arquitetura atual (confirmada no código)

- **Stack:** Node.js (>=18) puro, sem framework (`http`, `fs`, `crypto`). Entry point: `servidor.js`. Script: `npm start`.
- **Hospedagem:** Render.com Web Service (`node servidor.js`, porta via `PORT`). Plano/nível NÃO confirmado.
- **Páginas:**
  - `/` → `index.html` — cardápio do cliente, carrinho, checkout, acompanhamento de pedido
  - `/painel` → `painel.html` — Kanban (Novo / Em preparo / Saiu / Concluído), histórico, fechamento do dia, editor de cardápio e de horário, chat, impressão de comanda 80mm
  - `/garcom` e `/mesa.html` → tela do garçom (mesas 1-10)
  - `/mesa/<n>` → mesmo cardápio do cliente em modo mesa (QR da mesa)
- **Tempo real:** SSE (`/eventos` painel, `/eventos/cliente` cliente). Pedidos, status, chat, cardápio e situação aberto/fechado atualizam sem refresh.
- **Persistência:** arquivo `pedidos.json` (pedidos, cardápio, funcionamento, mesas, aceite automático). No Render, tenta `/var/data`; sem disco persistente, reinícios apagam dados — por isso o painel mantém backup em `localStorage`.
- **Autenticação do painel:** HTTP Basic Auth; usuário qualquer, senha comparada com `SENHA_PAINEL` (env) ou fallback no código — **trocar a senha e remover o fallback é pendência de segurança** (não executada sem autorização).
- **API pública:** `GET /api/cardapio`, `POST /api/pedido`, `GET /api/acompanhar/:id`, `POST /api/chat/cliente`, `GET /api/situacao`.
- **Checkout:** formulário próprio (nome, WhatsApp, endereço, pagamento Pix/Cartão na entrega/Dinheiro com troco) + abertura automática de conversa no WhatsApp da loja com a mensagem formatada do pedido.
- **Notícias boas:** site já tem modo aberto/fechado automático, cronômetro de prazo para o cliente, chat pedido↔loja, impressão de comanda, fechamento com CSV e resumo das 23h.

## 3. Cardápio cadastrado no código (29 itens)

### Burgers (5)
- Clássico — R$ 16,99 (antes 18,99)
- Caramelizado — R$ 19,99 (antes 21,99)
- Havaiano — R$ 19,99 (antes 21,99)
- Bacon com cheddar — R$ 19,99 (antes 21,99)
- Smash duplo — R$ 24,99 (antes 26,99)

### Supremos (4)
- Supremo Abacaxi com Bacon — R$ 26,99
- Supremo Caramelizado — R$ 24,99
- Supremo Bacon com Cheddar — R$ 24,99
- Smash Supremo Triplo — R$ 29,99

### Combos (5)
- Combo Clássico Individual — R$ 36,99
- Combo Clássico Casal — R$ 44,99
- Combo Smash Individual — R$ 49,99
- Combo Smash Casal — R$ 79,99
- Combo Amor & Bacon — R$ 54,99

### Acompanhamentos (5)
- Porção de Batata Frita — R$ 14,99
- Porção de Batata Frita com Bacon e Cheddar — R$ 17,99
- Batata Crinkle — R$ 17,99
- Batata Crinkle com Cheddar e Bacon — R$ 19,99
- Onion Rings — R$ 17,99

### Sucos (4) e Bebidas (9) — todos R$ 6,99 a R$ 15,99

**Complementos padrão dos burgers:** escolha de molho obrigatória (maionese verde/alho/apimentada), opcionais pagos (abacaxi na chapa R$ 3,99; cheddar R$ 3,99; bacon R$ 4,99; cebola caramelizada R$ 4,99; hambúrguer extra R$ 7,99), bebidas e sucos como adicionais.

**Não informado:** fotos individuais dos produtos (só há `capa.jpg`, `faixa.jpg`, `logo.png`, `textura.jpg`), embalagens, custos de ingredientes, fichas técnicas.

## 4. Operações confirmadas no código

- **Mesas:** 10 (sistema de mesa com QR `/mesa/n` e tela de garçom)
- **Taxa de entrega no site próprio:** R$ 0 (grátis) · **Pedido mínimo:** R$ 0
- **Prazos:** entrega 60 min, retirada 40 min (contados a partir do aceite da loja)
- **Aceite automático:** desligado por padrão (liga/desliga no painel)
- **Formas de pagamento no site:** Pix, Cartão (maquininha na entrega), Dinheiro (com troco)
- **Conclusão automática:** pedidos parados há mais de 120 min viram "concluído"
- **Funcionários/entregadores/fornecedores:** NÃO INFORMADOS no código

## 5. Financeiro — estado atual

- **Faturamento pelo site próprio:** calculado no painel (hoje, 7 dias, 30 dias, mês; com ticket médio, ranking de itens, formas de pagamento e exportação CSV).
- **Custos fixos/variáveis, despesas, taxas de plataforma, receitas do iFood:** NÃO INFORMADOS.
- **Lucro/margem por produto:** NÃO CALCULÁVEL ainda — faltam custo de cada ingrediente, embalagem, taxas e despesas. Portanto **não** há como afirmar lucratividade por item neste momento.

## 6. Pendências de implantação (ordem sugerida)

1. Segurança: trocar senha do painel e remover senha padrão do código; confirmar disco persistente ou banco no Render.
2. iFood: conexão oficial via OAuth2 (ver `runbook_ifood.md`). Nunca usar senha pessoal.
3. Financeiro: cadastrar insumos com fornecedor/preço/rendimento e montar fichas técnicas dos 29 itens.
4. Marketing: confirmar cidade de atendimento, público-alvo e identidade visual completa; conectar Instagram profissional (Graph API) somente após confirmar permissões reais.
5. Operações: cadastrar equipe, entregadores, fornecedores e estoque mínimo.

## 7. Histórico de alterações desta base

- 2026-12-15 — Criação inicial a partir da análise integral do código-fonte da Blaze Burger.
- 2026-12-15 — Cidade de atendimento confirmada pelo proprietário: Açailândia-MA.
- 2026-12-15 — Lista de bairros atendidos fornecida pelo proprietário (48 bairros dentro de Açailândia-MA).
- 2026-12-15 — Público-alvo definido pelo proprietário: todos os tipos e faixas etárias. Objetivo de marketing ainda não estruturado; foco atual é o reconhecimento do nome Blaze Burger em Açailândia-MA.
