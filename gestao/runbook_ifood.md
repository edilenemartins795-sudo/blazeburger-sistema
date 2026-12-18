# Blaze Burger — Runbook de integração oficial com o iFood (OAuth2)

_Regra inegociável: nunca pedir, usar ou armazenar senha pessoal, código de autenticação, token privado bruto ou chave secreta fora do canal seguro combinado. Pagamentos/Pix sempre exigem aprovação individual do proprietário, com valor, beneficiário, finalidade e taxas apresentados antes de qualquer ação._

## 1. O que foi confirmado

- A loja **BLAZEBURGER** existe no Portal do Parceiro (https://portal.ifood.com.br).
- Houve uma integração **OlaClick (PDV)** marcada como ativa no portal, mas o proprietário informou que **não usa mais**. Pendência: desativar/remover no portal para evitar cobrança ou conflito — só com confirmação do proprietário.
- A tela "Ativar integração por código" é para ativar parceiros de software já homologados; ela **não** cria credenciais de API para uma loja. Não existe "código" a digitar ali para a nossa integração própria.

## 2. Caminho oficial (Developer Portal)

1. Acessar https://developers.ifood.com.br e entrar com a conta da empresa.
2. Criar **um aplicativo próprio** da Blaze Burger (nome sugerido: "Blaze Burger — Gestão Interna") e anotar **Client ID** e **Client Secret**. O fluxo completo de cadastro está em https://developer.ifood.com.br/pt-BR/getting-started
3. Guardar as credenciais apenas no arquivo seguro local (`.env`, ver `.env.exemplo`) ou no cofre de variáveis da hospedagem. **Nunca** colar senha de login do portal em conversa.
4. Solicitar os escopos mínimos necessários para o nosso caso:
   - `order_tracker` — acompanhar pedidos (status, itens, horários)
   - `financial` — extratos, repasses, taxas/comissões (somente leitura)
   - `catalog` — somente se formos sincronizar cardápio (decisão posterior, com aprovação)
5. Autorização da loja (Merchant Authorization, Authorization Code Flow):
   - Gerar a URL oficial com o Client ID e os escopos, abrir no navegador **já logado** na conta BLAZEBURGER e clicar em autorizar.
   - O iFood redireciona com um `code` temporário (validade curta, uso único).
   - Trocar `code` + Client ID/Secret por `access_token` + `refresh_token` no endpoint oficial de token.
   - Com o token, obter o `merchant_id` da loja.
6. Testar somente leitura primeiro (pedidos recentes), conferir se os números batem com o painel, e só então ligar qualquer sincronização.

## 3. O que faremos com os dados (após conexão confirmada)

- **Comercial:** vendas por dia/hora, produtos mais vendidos, ticket médio, cancelamentos — cruzados com as vendas do site próprio.
- **Financeiro:** bruto do iFood × comissão/taxa × líquido recebido; fluxo de caixa por canal.
- **Operações:** horários de pico para dimensionar chapa/equipe; tempos de preparo.
- **Marketing:** só depois que Comercial + Financeiro validarem margem e estoque (trabalho integrado entre departamentos, com aprovação do proprietário para qualquer promoção, preço ou gasto com anúncios).

## 4. Alternativa imediata (enquanto o app não é aprovado)

Exportar relatórios pelo Portal do Parceiro (Relatórios → Vendas/Pedidos e Financeiro) em CSV/XLSX e colocar os arquivos na pasta do projeto. Com isso já dá para construir o diagnóstico comercial/financeiro sem esperar a API. Essa alternativa **não** substitui a integração, apenas não trava a implantação.

## 5. Critérios de "conectado"

Uma integração só será marcada como conectada após: (a) token válido obtido pelo fluxo oficial, (b) leitura de teste bem-sucedida e (c) conferência de um pedido conhecido. Antes disso, o status permanece "pendente".

## 6. Ações que sempre exigem aprovação específica do proprietário

Transferências/Pix; compras e contratación de serviços; gastos com anúncios; alterar preços; ativar promoções; mudar cardápio no iFood; qualquer publicação/deploy em produção; exclusões.
