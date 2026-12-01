# Beagá Pet · Site institucional

Site da **Beagá Pet**, espaço pet completo especializado em bem-estar e cuidado animal, no bairro Salgado Filho, em Belo Horizonte (MG).

O site é voltado para tutores que procuram **creche canina**, **hospedagem** e **banho & tosa**, e reúne em uma página os serviços, o horário de funcionamento e os canais de atendimento.

🔗 **Acesse:** https://pedrosouza347.github.io/beagapet-site/

---

## O que tem no site

| Seção | Conteúdo |
|---|---|
| **Início** | Chamada principal, atalhos para os serviços e selo de "Aberto agora / Fechado" calculado pelo horário de Brasília |
| **Serviços** | Creche canina, Hospedagem e Banho & Tosa, cada um com foto, benefícios, para quem é indicado e botão para agendar |
| **Primeira vez?** | Passo a passo para quem nunca deixou o cão na creche ou na hospedagem |
| **Por que a Beagá Pet** | Os quatro pilares da loja (Cuidado, Saúde, Diversão e Estética) e a nota 4,9 no Google |
| **Quem já é da casa** | Galeria com fotos reais do dia a dia da loja, que troca automaticamente todo dia às 13h |
| **Horários** | Tabela da semana com o dia de hoje destacado, além dos horários de entrega e retirada |
| **Contato** | Telefone, Instagram, endereço e mapa do Google |

## Informações da loja

- **Endereço:** R. Campina Verde, 905 – Salgado Filho, Belo Horizonte – MG, 30550-340
- **Telefone e WhatsApp:** (31) 3309-1074
- **Instagram:** [@beagapet](https://www.instagram.com/beagapet/)
- **Loja:** segunda a sábado, das 8h às 18h (domingo fechado)
- **Entrega e retirada:** segunda a sábado, das 9h às 17h

## Tecnologias

- HTML e CSS puros, sem frameworks e sem etapa de build
- JavaScript simples só para o status de aberto/fechado e as animações de entrada
- Fontes [Baloo 2](https://fonts.google.com/specimen/Baloo+2) e [Nunito](https://fonts.google.com/specimen/Nunito) (Google Fonts)
- Mapa incorporado do Google Maps
- Layout responsivo (computador, tablet e celular)
- Hospedagem gratuita no **GitHub Pages**

### Paleta de cores (tirada da logo)

| Cor | Hex |
|---|---|
| Laranja | `#F08C30` |
| Laranja escuro | `#D9701A` |
| Roxo | `#6E4E7E` |
| Roxo escuro | `#3F2A4F` |
| Lilás | `#E9DFF0` |
| Creme (fundo) | `#FFF9F3` |

## Estrutura

```
beagapet-site/
├── index.html      # página completa (HTML + CSS + JS)
├── logo.png        # logo da loja (foto de perfil do Instagram)
├── scripts/
│   └── instagram.py   # robô que busca as fotos do Instagram
├── .github/workflows/
│   └── site.yml       # agenda o robô (13h) e publica o site
├── fotos/          # fotos dos cães usadas no site
│   ├── parquinho.jpg, bolinha.jpg, dupla.jpg, soneca.jpg, shrek.jpg, caramelo.jpg
│   └── insta-*.jpg # fotos tiradas do Instagram da loja (galeria)
└── README.md
```

## Como ver no computador

Basta abrir o `index.html` no navegador. Se preferir um servidor local:

```bash
python -m http.server 5500
```

e acessar `http://localhost:5500`.

## Como editar

Todo o conteúdo fica no `index.html`. Os pontos mais comuns:

- **Logo:** é o arquivo `logo.png` na raiz (a foto de perfil do Instagram da loja). Ela aparece no topo, no rodapé e como ícone da aba do navegador. Para trocar, basta substituir o arquivo mantendo o nome.
- **Fotos do dia (galeria "Quem já é da casa"):** a galeria mostra 6 fotos sorteadas de uma lista e **troca sozinha todo dia às 13h (horário de Brasília)**. Todo visitante vê as mesmas fotos no mesmo dia, e se a página estiver aberta às 13h ela atualiza na hora. Para incluir uma foto nova, coloque o arquivo em `fotos/` e acrescente uma linha na lista `FOTOS`, no script do final do `index.html`. Use `alta: true` para fotos em pé, que podem ocupar os quadros altos.
- **WhatsApp:** todos os botões de agendamento abrem o WhatsApp (`https://wa.me/553133091074`) com uma mensagem pronta para cada serviço (creche, hospedagem, banho ou agendamento geral). Para trocar o número, substitua `553133091074` em todos os links `wa.me`. O texto da mensagem fica depois de `?text=`, codificado para URL.
- **Telefone:** procure por `3309-1074` e `tel:+553133091074` e troque em todos os lugares.
- **Horários:** edite a lista `<ul class="dias">` na seção *Horários*. Se mudar o horário de abertura ou fechamento, ajuste também os números `480` (8h) e `1080` (18h), em minutos, no script do final da página.
- **Fotos:** substitua os arquivos em `fotos/` mantendo o mesmo nome, ou troque o `src` das imagens.
- **Textos dos serviços:** cada serviço é um bloco `<article class="servico">` com os ids `creche`, `hospedagem` e `banho`.

## 🤖 Robô do Instagram

Todo dia às **13h (horário de Brasília)** um robô do GitHub Actions ([`.github/workflows/site.yml`](.github/workflows/site.yml) + [`scripts/instagram.py`](scripts/instagram.py)):

1. busca os posts mais recentes da **@beagapet** pela API oficial do Instagram;
2. **pula artes de promoção e avisos** (legendas com "Black Friday", "promoção", "desconto", "vagas", "feriado", "aniversário", "sorteio"…);
3. baixa até 12 fotos para `fotos/instagram/` e gera `fotos/instagram.json`;
4. salva no repositório e publica o site.

A galeria "Quem já é da casa" passa a sortear as fotos do dia entre essas, e cada foto abre o post original no Instagram. Enquanto o robô não estiver configurado (ou se trouxer menos de 6 fotos), a galeria continua usando as fotos fixas da lista `FOTOS` do `index.html`.

### Configuração (feita uma vez, pelo dono da conta @beagapet)

**1. Conta profissional no Instagram**
No app do Instagram: *Configurações e privacidade → Tipo de conta e ferramentas → Mudar para conta profissional* (Empresa). Se já for, pule.

**2. Criar o app na Meta e gerar o token**
1. Acesse [developers.facebook.com](https://developers.facebook.com/) e entre com a conta ligada à loja.
2. *Meus apps → Criar app*, e escolha o caso de uso **"Gerenciar mensagens e conteúdo no Instagram"** (API do Instagram).
3. No painel do app: *Casos de uso → Instagram → Configuração da API com login do Instagram*.
4. Em **"Gerar tokens de acesso"**, clique em *Adicionar conta*, entre com a **@beagapet** e autorize (a permissão necessária é `instagram_business_basic`). Se o Instagram pedir, aceite o convite de testador do app.
5. Clique em **Gerar token** e copie o valor. Ele vale 60 dias.

**3. Guardar o token no GitHub**
No repositório: *Settings → Secrets and variables → Actions → New repository secret*
- **Name:** `IG_TOKEN`
- **Secret:** o token copiado

**4. Testar**
*Actions → "Atualizar e publicar o site" → Run workflow.* Em cerca de 1 minuto a galeria já mostra as fotos do Instagram.

**5. Renovação do token (recomendado)**
O robô renova o token sozinho a cada execução. Para que ele consiga **guardar** o token renovado no GitHub, crie um token pessoal do GitHub:
*foto de perfil → Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token*, com acesso **só ao repositório `beagapet-site`** e a permissão **Secrets: Read and write**. Salve como secret `GH_PAT`, do mesmo jeito do passo 3.
Sem o `GH_PAT`, gere um token novo no passo 2 a cada ~60 dias. Se o token vencer, o GitHub envia um e-mail avisando que o robô falhou, e o site continua no ar com as últimas fotos.

### Ajustes opcionais

Em *Settings → Secrets and variables → Actions → aba Variables*:

| Variável | Para que serve | Exemplo |
|---|---|---|
| `IG_HASHTAG` | Usa **só** posts com essa hashtag na legenda (a loja escolhe o que vai para o site) | `#nosite` |
| `IG_EXCLUIR` | Troca a lista de palavras que fazem um post ser pulado | `promoção,desconto,vagas` |
| `IG_QTD` | Quantas fotos o robô mantém | `12` |
| `IG_TIPOS` | Tipos de post aceitos | `IMAGE,CAROUSEL_ALBUM` (sem vídeos) |

## Publicação

O site é publicado pelo **GitHub Pages** usando o GitHub Actions (workflow [`site.yml`](.github/workflows/site.yml)). Qualquer alteração enviada para a `main` atualiza o site em cerca de um minuto, e o robô do Instagram publica uma versão nova todo dia às 13h.

---

© Beagá Pet · Cuidado. Saúde. Diversão. Estética.
