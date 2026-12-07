# Guia Passo a Passo de Publicação nas Lojas (Google Play e Apple App Store)

Este guia foi escrito para você publicar os **2 aplicativos** do **Agenda de Boteco** na **Google Play Store (Android)** e na **Apple App Store (iPhone e iPad)**, mesmo que nunca tenha publicado um aplicativo antes.

Tudo está pronto para **copiar, colar e importar**: textos, respostas de formulários, comandos e **todas as 36 imagens** nos tamanhos exatos exigidos pelas lojas.

> **ATENÇÃO — Confira seu domínio e e-mail antes de colar:**
> Nos blocos abaixo usamos o domínio `https://agendadeboteco.com` e o e-mail `contato@inovacode.dev`. Se o domínio oficial publicado na Vercel for outro (por exemplo `https://agenda-do-boteco.inovacode.dev`), substitua o domínio em todos os links antes de enviar às lojas.

---

## 1. O que você vai publicar (resumo dos 2 apps)

| Informação | App 1 — Consumidor | App 2 — Dono do Bar |
| :--- | :--- | :--- |
| **Nome nas lojas** | `Agenda de Boteco` | `Bares - Agenda de Boteco` |
| **Para quem é** | Pessoas procurando bares, botecos e música ao vivo | Donos de bares e estabelecimentos parceiros |
| **Pasta no projeto** | `apps/mobile` | `apps/mobile-client` |
| **Identificador (Bundle ID / Package)** | `com.agenda.boteco` | `com.agenda.boteco.client` |
| **Versão atual no código** | `0.3.8` | `0.1.8` |
| **Login** | Opcional (Google, Apple ou código por e-mail) | Obrigatório (E-mail + senha, Google ou Apple) |
| **Preço / Anúncios** | Gratuito, sem anúncios, sem compras no app | Gratuito, sem anúncios, sem compras no app |
| **Link da Política de Privacidade** | `https://agendadeboteco.com/app/privacy` | `https://agendadeboteco.com/client/privacy` |
| **Link de Exclusão de Conta** | `https://agendadeboteco.com/app/delete-account` | `https://agendadeboteco.com/client/delete-account` |
| **Link de Suporte** | `https://agendadeboteco.com/support` | `https://agendadeboteco.com/support` |
| **Projeto EAS (já fixo no código)** | `14d06c33-6b50-40ef-81b6-ab4a404b3e7f` | `05db6b05-27b0-4690-9eb7-35706f4fb90b` |

### Dicionário rápido (sem termos complicados)

- **`.aab` (Android App Bundle):** é o arquivo do aplicativo Android que você envia para a Google Play.
- **`.ipa`:** é o arquivo do aplicativo iOS (iPhone/iPad) que vai para a Apple App Store.
- **Bundle ID / Package Name:** é o "CPF" único do aplicativo nas lojas (`com.agenda.boteco` e `com.agenda.boteco.client`). Nunca muda depois de publicado.
- **EAS (Expo Application Services):** é o serviço na nuvem da Expo que monta, assina e envia os arquivos `.aab` e `.ipa` para você.
- **TestFlight (Apple) e Teste Interno (Google):** áreas privadas onde você instala o app no seu celular para testar antes de liberar ao público.
- **OTP:** código numérico de 6 dígitos enviado por e-mail para entrar sem senha.
- **OTA (Over-The-Air):** atualização rápida de telas e correções que chega direto no celular do usuário sem precisar enviar um novo `.aab`/`.ipa` para revisão.

---

## 2. Todas as imagens prontas (só importar)

Todas as imagens obrigatórias já foram geradas, revisadas e salvas na pasta [`docs/store-assets/`](./store-assets/), nas dimensões exatas e sem transparência nos campos onde as lojas rejeitam canal alfa.

### App 1 — `Agenda de Boteco` (`docs/store-assets/agenda-de-boteco/`)

| Onde importar na loja | Pasta / Arquivo pronto | Dimensão e formato | Qtd. |
| :--- | :--- | :--- | :---: |
| **Google Play** → Ícone do app | [`docs/store-assets/agenda-de-boteco/play-store/icone-512x512.png`](./store-assets/agenda-de-boteco/play-store/icone-512x512.png) | `512 × 512 px` (PNG 32-bit, ≤ 1 MB) | 1 |
| **Google Play** → Gráfico de destaque | [`docs/store-assets/agenda-de-boteco/play-store/grafico-destaque-1024x500.png`](./store-assets/agenda-de-boteco/play-store/grafico-destaque-1024x500.png) | `1024 × 500 px` (PNG 24-bit, sem alfa) | 1 |
| **Google Play** → Capturas de tela (Telefone) | [`docs/store-assets/agenda-de-boteco/play-store/screenshots-celular/`](./store-assets/agenda-de-boteco/play-store/screenshots-celular/) (`01` a `04`) | `1080 × 1920 px` (PNG 24-bit, 9:16) | 4 |
| **Google Play** → Capturas de tela (Tablet 7" e 10") | [`docs/store-assets/agenda-de-boteco/play-store/screenshots-tablet/`](./store-assets/agenda-de-boteco/play-store/screenshots-tablet/) (`01` a `04`) | `1920 × 1200 px` (PNG 24-bit, 16:10) | 4 |
| **App Store** → Capturas iPhone 6.9" *(cobre todos os iPhones)* | [`docs/store-assets/agenda-de-boteco/app-store/iphone-6.9/`](./store-assets/agenda-de-boteco/app-store/iphone-6.9/) (`01` a `04`) | `1320 × 2868 px` (PNG 24-bit, sem alfa) | 4 |
| **App Store** → Capturas iPad 13" *(obrigatório: `supportsTablet: true`)* | [`docs/store-assets/agenda-de-boteco/app-store/ipad-13/`](./store-assets/agenda-de-boteco/app-store/ipad-13/) (`01` a `04`) | `2064 × 2752 px` (PNG 24-bit, sem alfa) | 4 |

> **Ícone na App Store:** você **não** precisa fazer upload manual do ícone na Apple. A App Store pega automaticamente o arquivo `apps/mobile/assets/icon.png` (`1024 × 1024 px`, sem transparência) que já está embutido no app.

### App 2 — `Bares - Agenda de Boteco` (`docs/store-assets/agenda-de-boteco-painel/`)

| Onde importar na loja | Pasta / Arquivo pronto | Dimensão e formato | Qtd. |
| :--- | :--- | :--- | :---: |
| **Google Play** → Ícone do app | [`docs/store-assets/agenda-de-boteco-painel/play-store/icone-512x512.png`](./store-assets/agenda-de-boteco-painel/play-store/icone-512x512.png) | `512 × 512 px` (PNG 32-bit, ≤ 1 MB) | 1 |
| **Google Play** → Gráfico de destaque | [`docs/store-assets/agenda-de-boteco-painel/play-store/grafico-destaque-1024x500.png`](./store-assets/agenda-de-boteco-painel/play-store/grafico-destaque-1024x500.png) | `1024 × 500 px` (PNG 24-bit, sem alfa) | 1 |
| **Google Play** → Capturas de tela (Telefone) | [`docs/store-assets/agenda-de-boteco-painel/play-store/screenshots-celular/`](./store-assets/agenda-de-boteco-painel/play-store/screenshots-celular/) (`01` a `04`) | `1080 × 1920 px` (PNG 24-bit, 9:16) | 4 |
| **Google Play** → Capturas de tela (Tablet 7" e 10") | [`docs/store-assets/agenda-de-boteco-painel/play-store/screenshots-tablet/`](./store-assets/agenda-de-boteco-painel/play-store/screenshots-tablet/) (`01` a `04`) | `1920 × 1200 px` (PNG 24-bit, 16:10) | 4 |
| **App Store** → Capturas iPhone 6.9" *(cobre todos os iPhones)* | [`docs/store-assets/agenda-de-boteco-painel/app-store/iphone-6.9/`](./store-assets/agenda-de-boteco-painel/app-store/iphone-6.9/) (`01` a `04`) | `1320 × 2868 px` (PNG 24-bit, sem alfa) | 4 |
| **App Store** → Capturas iPad 13" *(obrigatório: `supportsTablet: true`)* | [`docs/store-assets/agenda-de-boteco-painel/app-store/ipad-13/`](./store-assets/agenda-de-boteco-painel/app-store/ipad-13/) (`01` a `04`) | `2064 × 2752 px` (PNG 24-bit, sem alfa) | 4 |

> **Dica de fidelidade máxima (Apple Guideline 2.3.3):** as 36 imagens prontas foram reconstruídas a partir das telas reais do código. Se você quiser usar **prints tirados diretamente no seu celular físico** com dados reais de produção, basta salvar os 4 prints em `docs/store-assets/agenda-de-boteco/raw/01.png`..`04.png` (e/ou `agenda-de-boteco-painel/raw/01.png`..`04.png`) e rodar:
>
> ```bash
> python3 scripts/store/generate-store-assets.py
> ```
>
> O script emoldura automaticamente seus prints reais nos 4 tamanhos obrigatórios (Celular Play, Tablet Play, iPhone 6.9" e iPad 13") sem transparência.

> **Dica de aparência:** os dois apps hoje usam a mesma logo base em `icon.png`. Se futuramente você quiser um ícone visualmente diferente no `Bares - Agenda de Boteco` (por exemplo com fundo escuro ou selo "Painel"), basta trocar `apps/mobile-client/assets/icon.png` (`1024×1024` sem transparência) e rodar `python3 scripts/store/generate-store-assets.py`.

---

## 3. Etapa 0 — Preparação antes de abrir as lojas (faça 1 vez)

Faça estes 6 passos **em ordem** antes de começar a preencher as fichas nas lojas. Isso evita que seu app seja rejeitado.

### Passo 0.1 — Ter as contas de desenvolvedor ativas

1. **Google Play Console** (`https://play.google.com/console`):
   - Custa **US$ 25 (taxa única)**.
   - Requer verificação de identidade (documento ou CNPJ/D-U-N-S se for conta de organização).
   - **Atenção:** se for uma conta **pessoal** criada após 13/11/2023, o Google exige passar por **Teste Fechado com pelo menos 12 testadores por 14 dias seguidos** antes de liberar o botão de Produção. Contas de organização ou anteriores a 13/11/2023 podem ir direto de Teste Interno para Produção.
2. **Apple Developer Program** (`https://developer.apple.com`):
   - Custa **US$ 99 por ano**.
   - Ativa seu acesso ao **App Store Connect** (`https://appstoreconnect.apple.com`).
   - Pode levar até 48 horas após o pagamento para liberar.

### Passo 0.2 — Conferir se as páginas obrigatórias estão no ar

Abra os 5 links abaixo no navegador e confirme que **todos carregam sem erro (nada de página 404)**:

- `https://agendadeboteco.com/app/privacy`
- `https://agendadeboteco.com/app/delete-account`
- `https://agendadeboteco.com/client/privacy`
- `https://agendadeboteco.com/client/delete-account`
- `https://agendadeboteco.com/support`

> Se algum link der erro, faça o deploy dos projetos web na Vercel antes de enviar os apps. A Apple e o Google testam esses links automaticamente na revisão.

### Passo 0.3 — Criar as contas de teste para os revisores (Supabase de Produção)

Os revisores da Apple e do Google precisam testar os aplicativos por dentro. Eles **não** têm acesso ao seu e-mail para ler códigos de verificação, nem usam contas pessoais deles.

#### A) Conta de teste do App 1 (`Agenda de Boteco` — login por código OTP)

1. Acesse o painel do **Supabase de produção** (`https://supabase.com/dashboard`).
2. No menu lateral, clique em **Authentication → Sign In / Providers → Email** (ou **Configuration → Email**).
3. Localize o campo **Test OTPs** (ou *Test phone numbers and emails*).
4. Adicione o par abaixo e salve:
   - **E-mail:** `teste@gmail.com`
   - **Código:** `123456`
5. Pronto: sempre que o revisor digitar `teste@gmail.com` e o código `123456`, ele entra no app sem precisar abrir caixa de entrada.

#### B) Conta de teste do App 2 (`Bares - Agenda de Boteco` — login obrigatório com e-mail e senha)

1. Abra o próprio app **Bares - Agenda de Boteco** (ou `https://agendadeboteco.com/client/login`) apontando para **produção**.
2. Clique em **Criar conta** e cadastre um e-mail dedicado para revisão, por exemplo: `revisor-painel@inovacode.dev`, criando uma senha segura (guarde no seu gerenciador de senhas).
3. Conclua o cadastro de um **estabelecimento de demonstração** (ex.: *Boteco Demonstração*, em Florianópolis) e cadastre **1 ou 2 eventos publicados** (ou em rascunho) nesse bar.
4. Deixe essa conta ativa durante toda a revisão da Apple e do Google. Assim, ao entrar, o revisor vê Dashboard, Eventos, Artistas, Perfil e Métricas funcionando de verdade.

### Passo 0.4 — Configurar o Firebase (`google-services.json`) para push do App 2 no Android

O **App 2 (`Bares - Agenda de Boteco`)** envia notificações push. No Android, o Google exige um arquivo chamado `google-services.json` (do Firebase).

1. Acesse `https://console.firebase.google.com` e crie (ou abra) o projeto **Agenda de Boteco**.
2. Clique em **Adicionar app → Android**.
3. Em **Nome do pacote Android**, informe exatamente: `com.agenda.boteco.client`.
4. Baixe o arquivo `google-services.json` para o seu computador (**NUNCA salve dentro do git / repositório**).
5. Envie esse arquivo como segredo de arquivo no EAS (rode no terminal na pasta do projeto):

```bash
cd apps/mobile-client
eas env:create --environment preview    --name GOOGLE_SERVICES_JSON --type file --value ~/Downloads/google-services.json --visibility secret
eas env:create --environment production --name GOOGLE_SERVICES_JSON --type file --value ~/Downloads/google-services.json --visibility secret
cd ../..
```

6. Apague a cópia solta de `~/Downloads/google-services.json` depois de guardar uma cópia segura no seu gerenciador de senhas.

### Passo 0.5 — Conferir variáveis, credenciais de assinatura e Google Maps

1. Confirme que todas as variáveis de ambiente de produção já estão cadastradas no **EAS** (os comandos prontos estão em [`docs/setup/guia-variaveis-ambiente.html`](./setup/guia-variaveis-ambiente.html), Seção 8):
   - **App 1 (`apps/mobile`):** `EXPO_PUBLIC_SUPABASE_URL`, `EXPO_PUBLIC_SUPABASE_ANON_KEY`, `EXPO_PUBLIC_POSTHOG_KEY`, `EXPO_PUBLIC_POSTHOG_HOST`, `EXPO_PUBLIC_OTA_MANIFEST_URL`, `GOOGLE_MAPS_API_KEY_IOS`, `GOOGLE_MAPS_API_KEY_ANDROID`, `POSTHOG_CLI_API_KEY`, `POSTHOG_CLI_PROJECT_ID`.
   - **App 2 (`apps/mobile-client`):** `EXPO_PUBLIC_SUPABASE_URL`, `EXPO_PUBLIC_SUPABASE_ANON_KEY`, `EXPO_PUBLIC_POSTHOG_KEY`, `EXPO_PUBLIC_POSTHOG_HOST`, `EXPO_PUBLIC_WEB_URL`, `EXPO_PUBLIC_OTA_MANIFEST_URL`, `GOOGLE_SERVICES_JSON`, `POSTHOG_CLI_API_KEY`, `POSTHOG_CLI_PROJECT_ID`.
2. Faça login no EAS e gere as credenciais de assinatura uma única vez para **cada app** (deixe o EAS gerenciar certificados iOS, Keystore Android, App Store Connect API Key `.p8` e Google Service Account JSON):

```bash
pnpm dlx eas-cli@latest login

# App 1 (Consumidor)
cd apps/mobile && pnpm dlx eas-cli@latest credentials && cd ../..

# App 2 (Painel)
cd apps/mobile-client && pnpm dlx eas-cli@latest credentials && cd ../..
```

> **CUIDADO — Faça backup do Keystore Android:** depois que um app é publicado na Google Play, se você perder a chave de assinatura (Keystore), você pode ter dificuldade para publicar atualizações. O EAS guarda isso na nuvem para você, mas mantenha também o acesso seguro à conta Expo.

3. No **Google Cloud Console** (`https://console.cloud.google.com`), restrinja as chaves de mapa do App 1 (`GOOGLE_MAPS_API_KEY_IOS` para o Bundle ID `com.agenda.boteco`; `GOOGLE_MAPS_API_KEY_ANDROID` para o pacote `com.agenda.boteco` + SHA-1 do Keystore).
4. No **Apple Developer** (`https://developer.apple.com` → *Certificates, IDs & Profiles → Identifiers*), confirme que **Sign in with Apple** está marcado nos dois identificadores (`com.agenda.boteco` e `com.agenda.boteco.client`).

### Passo 0.6 — Gerar os arquivos de produção (`.aab` e `.ipa`)

Antes de gerar, confirme que a branch `release` está atualizada com o código que você quer publicar.

No terminal, na raiz do projeto, gere os builds de **produção** dos dois apps:

```bash
# App 1 — Agenda de Boteco (Android .aab + iOS .ipa)
cd apps/mobile
pnpm dlx eas-cli@latest build --platform all --profile production
cd ../..

# App 2 — Bares - Agenda de Boteco (Android .aab + iOS .ipa)
cd apps/mobile-client
pnpm dlx eas-cli@latest build --platform all --profile production
cd ../..
```

Quando cada build terminar no site `https://expo.dev` (leva cerca de 10 a 20 minutos):

- **Android:** clique em **Download** para baixar o arquivo **`.aab`** de cada app (o **1º envio** na Google Play precisa ser feito manualmente arrastando esse `.aab`; a partir do 2º envio, o robô automatiza!).
- **iOS:** depois de criar os apps na App Store Connect (Passos 4.2 e 5.2 abaixo), você pode enviar o `.ipa` direto pelo terminal com:

```bash
# App 1 — enviar iOS para App Store Connect / TestFlight
cd apps/mobile && pnpm dlx eas-cli@latest submit --platform ios --profile production --latest && cd ../..

# App 2 — enviar iOS para App Store Connect / TestFlight
cd apps/mobile-client && pnpm dlx eas-cli@latest submit --platform ios --profile production --latest && cd ../..
```

---

## 4. Parte 1 — Publicar o App 1: "Agenda de Boteco" (Consumidor)

### 4.1 Google Play Console (Android) — `com.agenda.boteco`

Acesse `https://play.google.com/console` e siga cada tela na ordem:

#### Passo 1: Criar o aplicativo

1. Clique em **Criar app** (canto superior direito).
2. Preencha exatamente:
   - **Nome do app:** `Agenda de Boteco`
   - **Idioma padrão:** `Português (Brasil)`
   - **App ou jogo:** `App`
   - **Gratuito ou pago:** `Gratuito`
3. Marque as declarações de políticas do Google e clique em **Criar app**.

#### Passo 2: Configurar o app (menu esquerdo → Painel → "Configurar o app")

Clique em cada item da lista na ordem em que o Google mostrar:

##### A) Política de Privacidade

Cole exatamente:

```txt
https://agendadeboteco.com/app/privacy
```

##### B) Acesso ao app (App access)

Marque **"Algumas funcionalidades têm acesso restrito"** (*Some functionality is restricted*) porque favoritar e avaliar bares exige login. Clique em **Adicionar instruções** e preencha:

| Campo | Valor para copiar |
| :--- | :--- |
| **Nome** | `Login de teste (favoritos e avaliações)` |
| **Nome de usuário / e-mail** | `teste@gmail.com` |
| **Senha** | *(deixe em branco — o app usa código OTP)* |

No campo **Qualquer outra informação**, cole:

```txt
O login é opcional. Buscar e visualizar bares, eventos e o mapa funciona sem conta.
O login só é necessário para salvar favoritos e avaliar estabelecimentos.

Para entrar como revisor (e-mail + código, sem senha):
1. Toque na aba "Perfil" e em "Entrar" (ou toque no coração de qualquer evento).
2. Escolha "Continuar com e-mail".
3. Informe o e-mail: teste@gmail.com
4. Toque em "Enviar código de acesso".
5. Na tela seguinte, digite o código fixo de teste: 123456
6. Toque em "Entrar". Você estará logado e poderá favoritar e avaliar bares.

Não é preciso abrir nenhum e-mail: 123456 é um código de teste fixo configurado no servidor exclusivamente para revisão.
```

##### C) Anúncios

- Marque: **"Não, meu app não contém anúncios"**.

##### D) Classificação de conteúdo (IARC)

1. Informe o e-mail `contato@inovacode.dev` e escolha a categoria **Todos os outros tipos de apps** (ou **Estilo de vida / Social**).
2. Responda o questionário:

| Pergunta | Resposta |
| :--- | :--- |
| Violência | **Não** |
| Conteúdo sexual / nudez | **Não** |
| Linguagem imprópria | **Não** |
| Substâncias controladas (álcool, tabaco, drogas) — o app **vende ou facilita compra**? | **Não** |
| O app **faz referência** a álcool / bares / vida noturna? | **Sim** |
| Jogos de azar / apostas | **Não** |
| Compras digitais no app | **Não** |
| Usuários interagem/trocam mensagens ou postam conteúdo livre? | **Não** |
| Compartilha localização do usuário com outros usuários? | **Não** |

3. Clique em **Salvar → Próxima → Enviar** e aceite a classificação gerada (16+ ou 18+).

##### E) Público-alvo e conteúdo

- **Faixas etárias:** marque **somente `18 anos ou mais`**. **Não** marque nenhuma faixa infantil.
- **"Seu app pode atrair crianças sem intenção?"** → **Não**.

##### F) Apps de notícias / COVID-19 / Apps governamentais / Recursos financeiros / Saúde

- **Apps de notícias:** Não.
- **Apps governamentais:** Não.
- **Recursos financeiros:** **"Meu app não oferece nenhum recurso financeiro"**.
- **Saúde:** **"Meu app não tem recursos de saúde"**.

##### G) Segurança dos dados (Data safety) — **preencha com atenção!**

Na tela inicial do questionário:

| Pergunta | Resposta |
| :--- | :--- |
| Seu app coleta ou compartilha algum dos tipos de dados exigidos? | **Sim** |
| Todos os dados coletados são criptografados em trânsito? | **Sim** |
| Quais métodos de criação de conta o app oferece? | Marque **OAuth** (Google/Apple) e **Nome de usuário e outras autenticações** (e-mail + código OTP). **Não** marque "senha". |
| URL de exclusão de conta | `https://agendadeboteco.com/app/delete-account` |
| Oferece exclusão de parte dos dados sem excluir a conta? | **Sim** — mesma URL `https://agendadeboteco.com/app/delete-account` (ou **Não**, campo opcional) |

Na lista de **Tipos de dados**, marque **EXATAMENTE** os 6 tipos abaixo (deixe todos os outros desmarcados):

| Categoria → Tipo de dado | Coletado | Compartilhado | Finalidade | Opcional? | Processado de forma efêmera? |
| :--- | :---: | :---: | :--- | :---: | :---: |
| **Localização → Localização precisa** | Sim | Sim *(Google Maps)* | Funcionalidade do app | **Sim** (opcional) | Sim *(não gravada no servidor)* |
| **Informações pessoais → Nome** | Sim | Não | Funcionalidade do app; Gerenciamento de conta | **Sim** (só se logar) | Não |
| **Informações pessoais → Endereço de e-mail** | Sim | Não | Funcionalidade do app; Gerenciamento de conta | **Sim** (só se logar) | Não |
| **Informações pessoais → IDs do usuário** | Sim | Não | Funcionalidade do app; Gerenciamento de conta; Análise | **Sim** | Não |
| **Atividade no app → Interações no app** *(favoritos, avaliações, telas abertas via PostHog sem PII)* | Sim | Não | Funcionalidade do app; Análise; Personalização | **Sim** | Não |
| **Informações e desempenho do app → Registros de falhas** *(PostHog Error Tracking sem PII)* | Sim | Não | Funcionalidade do app; Análise | Não *(automático para corrigir erros)* | Não |

> **Não marque:** Telefone, Fotos/Vídeos, Arquivos, Contatos, Dados financeiros, Saúde, Mensagens, Histórico web, Apps instalados, nem IDs de publicidade.

##### H) Selecionar categoria do app e detalhes de contato

- **Categoria:** `Comida e bebida`
- **Tags:** `Bares`, `Eventos`, `Vida noturna`, `Música ao vivo` (selecione as mais próximas na lista do Google)
- **E-mail:** `contato@inovacode.dev`
- **Telefone:** *(opcional — deixe em branco se não tiver número comercial)*
- **Site:** `https://agendadeboteco.com`

##### I) Configurar a página "Detalhes do app" (Store listing)

Copie e cole os textos abaixo:

**Nome do app (máx. 30 caracteres):**

```txt
Agenda de Boteco
```

**Descrição breve (máx. 80 caracteres):**

```txt
Descubra bares, botecos e os melhores eventos de música ao vivo perto de você.
```

**Descrição completa (máx. 4000 caracteres):**

```txt
A Agenda de Boteco é o seu guia da noite. Descubra os melhores bares, botecos e eventos de música ao vivo da sua cidade — tudo em um só lugar, sem complicação.

O QUE VOCÊ ENCONTRA

• Eventos perto de você: shows, happy hours, sertanejo, samba, pagode, rock, MPB e muito mais, com data, horário e valor do couvert.
• Semáforo em tempo real: veja o que está acontecendo agora, o que começa em breve e o que já acabou antes de sair de casa.
• Bares e botecos no mapa: explore os pontos da cidade pelo estilo musical, pela vibe e pela distância exata.
• Filtros inteligentes: busque por estilo de música, distância ("Perto de mim"), pet friendly, mesa na calçada, telão para jogos e "aberto agora".
• Favoritos e avaliações: salve os eventos e lugares que você não quer perder, avalie os bares que visitou e leve sua lista para qualquer dispositivo.
• Direto ao ponto: chame o bar no WhatsApp ou trace a rota no mapa com um toque.

GRATUITO E SEM ANÚNCIOS

O app é 100% gratuito, sem anúncios e sem compras dentro do app. Você pode explorar tudo sem criar conta. Pedimos sua localização apenas quando você toca em "Perto de mim" — e você pode recusar e escolher a cidade manualmente a qualquer momento.

Baixe agora e descubra a melhor agenda de boteco da sua cidade.

Aviso: conteúdo destinado a maiores de 18 anos. Beba com responsabilidade.
```

Agora **importe as imagens prontas** da pasta `docs/store-assets/agenda-de-boteco/play-store/`:

1. **Ícone do app:** importe `icone-512x512.png`.
2. **Gráfico de destaque:** importe `grafico-destaque-1024x500.png`.
3. **Capturas de tela do telefone:** selecione e importe os 4 arquivos de `screenshots-celular/` (`01` a `04`).
4. **Capturas de tela de tablet (7" e 10"):** selecione e importe os 4 arquivos de `screenshots-tablet/` (`01` a `04`).
5. **Vídeo:** deixe em branco e clique em **Salvar**.

#### Passo 3: Enviar o arquivo `.aab` e lançar

1. No menu esquerdo, vá em **Testar e lançar → Testes → Teste interno** (recomendado para validar primeiro) ou **Produção**.
2. Em **Países/regiões**, clique em **Adicionar países** e marque **Brasil**.
3. Clique em **Criar nova versão**.
4. Na área **App Bundles**, clique em **Fazer upload** e arraste o arquivo **`.aab`** do App 1 baixado no Passo 0.6.
5. **Nome da versão:** `0.3.8 (1)` *(ou o número de versão exibido automaticamente)*.
6. **Notas da versão (`pt-BR`):**

```txt
Primeira versão do Agenda de Boteco: descubra bares, botecos e eventos de música ao vivo perto de você, filtre por estilo musical e diferenciais do bar, explore o mapa e salve seus favoritos.
```

7. Clique em **Próxima → Salvar → Enviar para revisão**.
8. Se enviou para **Teste interno**, instale no seu Android, valide tudo e depois clique em **Promover versão → Produção** *(lembrando da regra de Teste Fechado caso sua conta seja pessoal pós-13/11/2023)*.

---

### 4.2 Apple App Store Connect (iPhone e iPad) — `com.agenda.boteco`

Acesse `https://appstoreconnect.apple.com` e siga na ordem:

#### Passo 1: Criar o registro do app

1. Clique em **Apps → "+" → Novo App**.
2. Preencha:
   - **Plataformas:** marque **iOS**
   - **Nome:** `Agenda de Boteco`
   - **Idioma principal:** `Português (Brasil)`
   - **ID do pacote (Bundle ID):** selecione `com.agenda.boteco`
   - **SKU:** `agenda-de-boteco-ios`
   - **Acesso do usuário:** `Acesso total` (*Full Access*)
3. Clique em **Criar**.
4. Vá em **Informações do app → Informações gerais** e **anote o número `Apple ID`** (ex.: `674xxxxxxx`). Você vai precisar dele na Parte 3 para o robô de deploy automático (`ASC_APP_ID`).

#### Passo 2: Informações do app, Categorias, Classificação Etária e Preço

1. **Informações do app → Categoria:**
   - **Principal:** `Comida e bebida` (*Food & Drink*)
   - **Secundária:** `Estilo de vida` (*Lifestyle*)
2. **Direitos de conteúdo:** marque **Não** *(o catálogo é curado pelo próprio serviço; mapas são via Google Maps Platform sob os termos da licença)*.
3. **Classificação etária (Age Rating → Editar):**
   - Marque **Nenhum** (*None*) em todas as opções, **EXCETO**:
   - **Uso ou referências a álcool, tabaco ou drogas:** selecione **Pouco frequente / Moderado** (*Infrequent/Mild*).
   - **Acesso irrestrito à web:** `Não`. **Jogos de azar:** `Não`. **Feito para crianças:** `Não`.
   - Salve e aceite a classificação retornada (**17+** ou **16+**).
4. **Preços e disponibilidade:**
   - **Preço:** `Grátis (R$ 0,00)`.
   - **Disponibilidade:** clique em **Editar** e selecione **Brasil**.

#### Passo 3: Privacidade do app (App Privacy)

1. No menu esquerdo, clique em **Privacidade do app**.
2. Em **URL da Política de Privacidade**, cole:

```txt
https://agendadeboteco.com/app/privacy
```

3. Clique em **Começar** → *"Você ou seus parceiros coletam dados deste app?"* → **Sim**.
4. Marque os **6 tipos de dados** abaixo e configure cada um exatamente assim:

| Categoria Apple → Tipo de dado | Finalidade (*Purpose*) | Vinculado ao usuário? (*Linked*) | Usado para rastreamento? (*Tracking*) |
| :--- | :--- | :---: | :---: |
| **Localização → Localização precisa** | Funcionalidade do app | **Sim** | **Não** |
| **Informações de contato → Nome** | Funcionalidade do app | **Sim** | **Não** |
| **Informações de contato → Endereço de e-mail** | Funcionalidade do app | **Sim** | **Não** |
| **Identificadores → ID de usuário** | Funcionalidade do app · Análises | **Sim** | **Não** |
| **Dados de uso → Interação com o produto** *(favoritos, avaliações, telas via PostHog)* | Funcionalidade do app · Personalização · Análises | **Sim** | **Não** |
| **Diagnósticos → Dados de falhas (Crash Data)** *(PostHog Error Tracking)* | Funcionalidade do app · Análises | **Não** *(código aleatório sem PII)* | **Não** |

5. Clique em **Publicar** na seção de Privacidade. *(Como nenhum dado é usado para Tracking, o app NÃO precisa do popup de App Tracking Transparency / ATT.)*

#### Passo 4: Preencher a ficha da versão (`1.0` / `0.3.8`)

No menu esquerdo, clique em **iOS App → Preparar para envio**:

##### Imagens (Capturas de tela)

1. Na aba **Tela de 6,9" (iPhone)**: arraste os 4 arquivos de [`docs/store-assets/agenda-de-boteco/app-store/iphone-6.9/`](./store-assets/agenda-de-boteco/app-store/iphone-6.9/) (`01` a `04`).
   - *A Apple usa automaticamente essas capturas para todos os tamanhos de iPhone menores.*
2. Na aba **Tela de 13" (iPad)**: arraste os 4 arquivos de [`docs/store-assets/agenda-de-boteco/app-store/ipad-13/`](./store-assets/agenda-de-boteco/app-store/ipad-13/) (`01` a `04`).
   - *Obrigatório porque o app aceita iPad (`supportsTablet: true`).*

##### Textos (copiar e colar)

- **Subtítulo** *(fica em Informações do app → Subtítulo, máx. 30 caracteres)*:

```txt
Bares e eventos perto de você
```

- **Texto promocional (máx. 170 caracteres):**

```txt
Descubra bares, botecos e os melhores eventos de música ao vivo perto de você. 100% gratuito e sem anúncios.
```

- **Descrição (máx. 4000 caracteres):**

```txt
A Agenda de Boteco é o seu guia da noite. Descubra os melhores bares, botecos e eventos de música ao vivo da sua cidade — tudo em um só lugar, sem complicação.

O QUE VOCÊ ENCONTRA

• Eventos perto de você: shows, happy hours, sertanejo, samba, pagode, rock, MPB e muito mais, com data, horário e valor do couvert.
• Semáforo em tempo real: veja o que está acontecendo agora, o que começa em breve e o que já acabou antes de sair de casa.
• Bares e botecos no mapa: explore os pontos da cidade pelo estilo musical, pela vibe e pela distância exata.
• Filtros inteligentes: busque por estilo de música, distância ("Perto de mim"), pet friendly, mesa na calçada, telão para jogos e "aberto agora".
• Favoritos e avaliações: salve os eventos e lugares que você não quer perder, avalie os bares que visitou e leve sua lista para qualquer dispositivo.
• Direto ao ponto: chame o bar no WhatsApp ou trace a rota no mapa com um toque.

GRATUITO E SEM ANÚNCIOS

O app é 100% gratuito, sem anúncios e sem compras dentro do app. Você pode explorar tudo sem criar conta. Pedimos sua localização apenas quando você toca em "Perto de mim" — e você pode recusar e escolher a cidade manualmente a qualquer momento.

Baixe agora e descubra a melhor agenda de boteco da sua cidade.

Aviso: conteúdo destinado a maiores de 18 anos. Beba com responsabilidade.
```

- **Palavras-chave (máx. 100 caracteres, sem espaços após vírgula):**

```txt
bar,boteco,evento,show,música,balada,vida noturna,agenda,happy hour,sertanejo,samba,pagode,rock
```

- **URL de suporte:** `https://agendadeboteco.com/support`
- **URL de marketing (opcional):** `https://agendadeboteco.com`
- **Copyright:** `2026 Inovacode`

#### Passo 5: Selecionar o Build, preencher Informações para Revisão e Enviar

1. Se ainda não enviou o `.ipa`, rode o comando do Passo 0.6 (`eas submit --platform ios --profile production --latest` dentro de `apps/mobile`). Aguarde ~10 minutos até o build aparecer no TestFlight.
2. Na seção **Compilação (Build)**, clique em **"+"** e selecione o build recém-enviado.
   - *Conformidade de exportação (criptografia):* o código já envia `usesNonExemptEncryption: false` automaticamente. Se a tela ainda perguntar, responda **Não** (usa apenas HTTPS padrão).
3. Em **Informações para revisão do app (App Review Information)**:
   - Marque **Login obrigatório** (*Sign-in required*) para o revisor conseguir testar favoritos e avaliações.
   - **Nome de usuário:** `teste@gmail.com`
   - **Senha:** `123456`
   - **Contato:** seu nome, telefone com `+55` e `contato@inovacode.dev`.
   - **Observações (Notes):** cole exatamente:

```txt
O login é OPCIONAL. Buscar, filtrar e ver bares, eventos e o mapa funciona sem conta.
O login só é necessário para salvar favoritos e avaliar bares.

Como o app usa login por código (OTP) sem senha, criamos um código fixo de teste para revisão:
1. Toque na aba "Perfil" e em "Entrar" (ou toque em favoritar qualquer item).
2. Escolha "Continuar com e-mail".
3. Informe o e-mail: teste@gmail.com
4. Toque em "Enviar código de acesso".
5. Digite o código: 123456 e toque em "Entrar".

LOCALIZAÇÃO: pedida apenas em primeiro plano ("When In Use") quando o usuário toca em "Perto de mim". Se recusar, o usuário escolhe a cidade manualmente sem bloqueio.
EXCLUSÃO DE CONTA: disponível dentro do app em Perfil → Excluir conta.
O app é gratuito, sem anúncios e sem compras no app.
```

4. Em **Lançamento da versão**, escolha **Lançar esta versão automaticamente** (ou manualmente se preferir controlar o dia).
5. Clique em **Salvar** e depois em **Adicionar para revisão → Enviar para revisão**.

---

## 5. Parte 2 — Publicar o App 2: "Bares - Agenda de Boteco" (Dono do Bar)

> **Diferenças importantes em relação ao App 1:**
> - Este app é voltado para **donos de bares/estabelecimentos** gerenciarem eventos, perfil, cardápio, artistas e métricas.
> - **Login é obrigatório** logo na primeira tela.
> - **Não usa GPS / localização do usuário.**
> - Usa **Galeria de fotos e Arquivos PDF** (para o dono enviar capa, logo e cardápio do bar) e **Notificações push** (para alertas do painel).

### 5.1 Google Play Console (Android) — `com.agenda.boteco.client`

No Google Play Console, clique em **Todos os apps → Criar app**:

#### Passo 1: Criar o aplicativo

- **Nome do app:** `Bares - Agenda de Boteco`
- **Idioma padrão:** `Português (Brasil)`
- **App ou jogo:** `App`
- **Gratuito ou pago:** `Gratuito`

#### Passo 2: Configurar o app

##### A) Política de Privacidade

```txt
https://agendadeboteco.com/client/privacy
```

##### B) Acesso ao app (App access)

Marque **"Todas ou algumas funcionalidades têm acesso restrito"** e adicione a conta de demonstração criada no Passo 0.3B:

| Campo | Valor para copiar |
| :--- | :--- |
| **Nome** | `Conta de demonstração (dono de bar)` |
| **Nome de usuário / e-mail** | `revisor-painel@inovacode.dev` *(ou o e-mail que você criou no Passo 0.3B)* |
| **Senha** | *(a senha que você criou no Passo 0.3B)* |

No campo **Qualquer outra informação**, cole:

```txt
Este aplicativo é o painel de gestão para donos de bares e estabelecimentos parceiros do Agenda de Boteco.

Para testar todas as telas como revisor:
1. Na tela de login, mantenha a aba "Entrar".
2. Informe o e-mail e a senha fornecidos acima e toque em "Entrar".
3. Você terá acesso direto ao painel de um estabelecimento de demonstração com Dashboard, Eventos, Artistas, Perfil do bar, Métricas e Configurações (incluindo exclusão de conta).

O app é gratuito, sem anúncios e sem compras no app.
```

##### C) Anúncios

- Marque: **"Não, meu app não contém anúncios"**.

##### D) Classificação de conteúdo (IARC)

- Categoria: **Todos os outros tipos de apps** (Negócios / Produtividade / Estilo de vida).
- **Violência, sexo, linguagem imprópria, apostas, compras:** `Não`.
- **Venda/facilitação de álcool:** `Não` *(apenas divulgação de agenda cultural/eventos de bares)*.
- **Referência a bares / álcool / vida noturna:** `Sim`.
- **Interação livre/chat entre usuários:** `Não`.

##### E) Público-alvo e conteúdo

- Marque **somente `18 anos ou mais`**.
- **"Atrai crianças sem intenção?"** → **Não**.

##### F) Apps governamentais / Recursos financeiros / Saúde / Notícias

- Todos: **Não / Nenhum**.

##### G) Segurança dos dados (Data safety)

Na tela inicial:

| Pergunta | Resposta |
| :--- | :--- |
| Coleta ou compartilha dados exigidos? | **Sim** |
| Dados criptografados em trânsito? | **Sim** |
| Métodos de criação de conta | Marque **Nome de usuário e senha**, **OAuth** (Google/Apple) e **Nome de usuário e outras autenticações** (verificação por código OTP no cadastro) |
| URL de exclusão de conta | `https://agendadeboteco.com/client/delete-account` |
| Exclusão parcial sem excluir a conta? | **Não** *(ou **Sim** usando a mesma URL)* |

Na lista de **Tipos de dados**, marque **EXATAMENTE** os 6 tipos abaixo (**NÃO marque Localização!**):

| Categoria → Tipo de dado | Coletado | Compartilhado | Finalidade | Opcional? |
| :--- | :---: | :---: | :--- | :---: |
| **Informações pessoais → Endereço de e-mail** | Sim | Não | Funcionalidade do app; Gerenciamento de conta | Não *(obrigatório para conta)* |
| **Informações pessoais → IDs do usuário** | Sim | Não | Funcionalidade do app; Gerenciamento de conta; Análise | Não |
| **Fotos e vídeos → Fotos** *(logo, capa, fotos de cardápio e banner de eventos enviados pelo dono)* | Sim | Não | Funcionalidade do app | **Sim** (opcional) |
| **Arquivos e documentos → Arquivos e documentos** *(cardápio em PDF enviado pelo dono)* | Sim | Não | Funcionalidade do app | **Sim** (opcional) |
| **Atividade no app → Interações no app** *(telas abertas via PostHog sem PII)* | Sim | Não | Funcionalidade do app; Análise | Não |
| **Informações e desempenho do app → Registros de falhas** *(PostHog Error Tracking sem PII)* | Sim | Não | Funcionalidade do app; Análise | Não |
| **IDs de dispositivo ou outros IDs** *(token de notificação push FCM/Expo, só se ativar alertas)* | Sim | Não | Funcionalidade do app | **Sim** (opcional) |

> **Não marque:** Localização precisa/aproximada, Contatos, Mensagens, Saúde, Dados financeiros, Histórico web nem IDs de publicidade.

##### H) Categoria e contato

- **Categoria:** `Negócios` *(alternativa aceita: `Comida e bebida`)*
- **E-mail:** `contato@inovacode.dev`
- **Site:** `https://agendadeboteco.com/client`

##### I) Detalhes do app (Store listing)

**Nome do app (máx. 30 caracteres):**

```txt
Bares - Agenda de Boteco
```

*(24 caracteres — cabe no limite de 30 caracteres do Google Play e da App Store e diferencia o ícone na tela inicial do celular do app consumidor `Agenda de Boteco`.)*

**Descrição breve (máx. 80 caracteres):**

```txt
Gerencie a agenda de eventos, perfil, cardápio e músicos do seu bar ou boteco.
```

**Descrição completa (máx. 4000 caracteres):**

```txt
O app Bares - Agenda de Boteco é o aplicativo oficial para donos de bares, botecos, pubs e casas de show divulgarem sua programação direto no Agenda de Boteco.

TUDO O QUE VOCÊ FAZ PELO CELULAR OU TABLET

• Publique eventos em minutos: cadastre nome, atração, data, horário, banner, estilo musical e valor do couvert — com suporte a eventos recorrentes em série e rascunhos.
• Mantenha o perfil da sua casa atualizado: edite fotos, logo, capa, horários de funcionamento, diferenciais (pet friendly, mesa na calçada, telão, sinuca), WhatsApp, Instagram e cardápio em PDF ou fotos.
• Encontre artistas e músicos: explore músicos cadastrados na sua região filtrando por estilo musical e faixa de cachê, e fale direto pelo WhatsApp ou Instagram.
• Acompanhe resultados reais: veja visualizações, cliques em mapa, cliques no contato e favoritos dos seus eventos somando app e site.
• Alertas do painel: ative notificações push para acompanhar novidades da sua casa.

GRATUITO E SEM ANÚNCIOS

Crie a conta do seu estabelecimento gratuitamente, cadastre seu bar em poucos passos e coloque sua agenda no radar de quem está procurando onde curtir a noite hoje.

Aviso: aplicativo destinado a gestores de estabelecimentos e maiores de 18 anos.
```

Agora **importe as imagens prontas** da pasta `docs/store-assets/agenda-de-boteco-painel/play-store/`:

1. **Ícone do app:** importe `icone-512x512.png`.
2. **Gráfico de destaque:** importe `grafico-destaque-1024x500.png`.
3. **Capturas de tela do telefone:** importe os 4 arquivos de `screenshots-celular/` (`01` a `04`).
4. **Capturas de tela de tablet (7" e 10"):** importe os 4 arquivos de `screenshots-tablet/` (`01` a `04`).

#### Passo 3: Enviar o `.aab` e lançar

1. Selecione o país **Brasil**.
2. Crie a nova versão e faça upload manual do arquivo **`.aab`** do App 2 (`apps/mobile-client`).
3. **Nome da versão:** `0.1.8 (1)`.
4. **Notas da versão (`pt-BR`):**

```txt
Primeira versão do app Bares - Agenda de Boteco: cadastre e gerencie eventos do seu estabelecimento, atualize perfil e cardápio, descubra músicos da sua região e acompanhe as métricas dos seus eventos.
```

5. Salve e clique em **Enviar para revisão**.

---

### 5.2 Apple App Store Connect (iPhone e iPad) — `com.agenda.boteco.client`

No App Store Connect (`https://appstoreconnect.apple.com`), clique em **Apps → "+" → Novo App**:

#### Passo 1: Criar o registro do app

- **Plataformas:** `iOS`
- **Nome:** `Bares - Agenda de Boteco`
- **Idioma principal:** `Português (Brasil)`
- **Bundle ID:** selecione `com.agenda.boteco.client`
- **SKU:** `agenda-de-boteco-painel-ios`
- **Acesso do usuário:** `Acesso total`
- Vá em **Informações do app → Informações gerais** e **anote o número `Apple ID`** (vai para a variável `ASC_APP_ID_CLIENT` no GitHub).

#### Passo 2: Categorias, Classificação Etária e Preço

- **Categoria principal:** `Negócios` (*Business*) · **Secundária:** `Comida e bebida` (*Food & Drink*).
- **Direitos de conteúdo:** `Não`.
- **Classificação etária:** tudo `Nenhum`, exceto **Referências a álcool, tabaco ou drogas** = **Pouco frequente / Moderado** (*Infrequent/Mild*). **Feito para crianças:** `Não`. Aceite a classificação (**17+** / **16+**).
- **Preço e disponibilidade:** `Grátis`, país **Brasil**.

#### Passo 3: Privacidade do app (App Privacy)

1. **URL da Política de Privacidade:**

```txt
https://agendadeboteco.com/client/privacy
```

2. Marque **"Sim, coletamos dados"** e configure os **6 tipos** abaixo (**NÃO marque Localização!**):

| Categoria Apple → Tipo de dado | Finalidade (*Purpose*) | Vinculado ao usuário? | Rastreamento (*Tracking*)? |
| :--- | :--- | :---: | :---: |
| **Informações de contato → Endereço de e-mail** | Funcionalidade do app | **Sim** | **Não** |
| **Identificadores → ID de usuário** | Funcionalidade do app · Análises | **Sim** | **Não** |
| **Identificadores → ID do dispositivo** *(token de notificação push, opcional)* | Funcionalidade do app | **Sim** | **Não** |
| **Conteúdo do usuário → Fotos ou vídeos / Outro conteúdo** *(capa, logo, banner e cardápio enviados pelo dono)* | Funcionalidade do app | **Sim** | **Não** |
| **Dados de uso → Interação com o produto** *(PostHog sem PII)* | Funcionalidade do app · Análises | **Não** *(código aleatório)* | **Não** |
| **Diagnósticos → Dados de falhas (Crash Data)** *(PostHog Error Tracking)* | Funcionalidade do app · Análises | **Não** *(código aleatório)* | **Não** |

3. Clique em **Publicar**. *(Sem tracking → sem necessidade de ATT.)*

#### Passo 4: Preencher a ficha da versão

##### Imagens (Capturas de tela)

1. **Tela de 6,9" (iPhone):** arraste os 4 arquivos de [`docs/store-assets/agenda-de-boteco-painel/app-store/iphone-6.9/`](./store-assets/agenda-de-boteco-painel/app-store/iphone-6.9/) (`01` a `04`).
2. **Tela de 13" (iPad):** arraste os 4 arquivos de [`docs/store-assets/agenda-de-boteco-painel/app-store/ipad-13/`](./store-assets/agenda-de-boteco-painel/app-store/ipad-13/) (`01` a `04`).

##### Textos (copiar e colar)

- **Subtítulo (em Informações do app, máx. 30 caracteres):**

```txt
Divulgue eventos do seu bar
```

- **Texto promocional (máx. 170 caracteres):**

```txt
Gerencie a agenda de eventos, perfil, cardápio, artistas e métricas do seu bar direto pelo celular ou iPad.
```

- **Descrição (máx. 4000 caracteres):**

```txt
O app Bares - Agenda de Boteco é o aplicativo oficial para donos de bares, botecos, pubs e casas de show divulgarem sua programação direto no Agenda de Boteco.

TUDO O QUE VOCÊ FAZ PELO CELULAR OU IPAD

• Publique eventos em minutos: cadastre nome, atração, data, horário, banner, estilo musical e valor do couvert — com suporte a eventos recorrentes em série e rascunhos.
• Mantenha o perfil da sua casa atualizado: edite fotos, logo, capa, horários de funcionamento, diferenciais (pet friendly, mesa na calçada, telão, sinuca), WhatsApp, Instagram e cardápio em PDF ou fotos.
• Encontre artistas e músicos: explore músicos cadastrados na sua região filtrando por estilo musical e faixa de cachê, e fale direto pelo WhatsApp ou Instagram.
• Acompanhe resultados reais: veja visualizações, cliques em mapa, cliques no contato e favoritos dos seus eventos somando app e site.
• Alertas do painel: ative notificações push para acompanhar novidades da sua casa.

GRATUITO E SEM ANÚNCIOS

Crie a conta do seu estabelecimento gratuitamente, cadastre seu bar em poucos passos e coloque sua agenda no radar de quem está procurando onde curtir a noite hoje.

Aviso: aplicativo destinado a gestores de estabelecimentos e maiores de 18 anos.
```

- **Palavras-chave (máx. 100 caracteres, sem espaços após vírgula):**

```txt
gestão,bar,boteco,eventos,agenda,músicos,artistas,cardápio,divulgação,restaurante,pub,show
```

- **URL de suporte:** `https://agendadeboteco.com/support`
- **URL de marketing:** `https://agendadeboteco.com`
- **Copyright:** `2026 Inovacode`

#### Passo 5: Selecionar o Build, preencher Informações para Revisão e Enviar

1. Envie o `.ipa` com `eas submit --platform ios --profile production --latest` dentro de `apps/mobile-client` (Passo 0.6) e selecione o build na seção **Compilação (Build)**.
2. **Export Compliance:** já resolvido automaticamente (`usesNonExemptEncryption: false`). Se aparecer pergunta manual, marque **Não**.
3. **App Review Information:**
   - Marque **Login obrigatório** (*Sign-in required*).
   - **Nome de usuário:** `revisor-painel@inovacode.dev` *(conta criada no Passo 0.3B)*
   - **Senha:** *(a senha que você criou no Passo 0.3B)*
   - **Observações (Notes):** cole:

```txt
Este aplicativo é o painel de gestão para donos de bares e estabelecimentos parceiros do Agenda de Boteco.

Para testar como revisor:
1. Na aba "Entrar", informe o e-mail e a senha fornecidos acima e toque em "Entrar".
2. Você acessará diretamente um estabelecimento de demonstração com Dashboard, Eventos, Artistas, Perfil do bar, Métricas e Configurações.
3. Também é possível criar uma conta nova pela aba "Criar conta" (verificação por código no e-mail, Google ou Sign in with Apple).

PERMISSÕES:
- Fotos: solicitada apenas quando o dono toca para enviar capa, logo ou foto do cardápio.
- Notificações push: opcional, controlada nas configurações do painel.
- Exclusão de conta: disponível dentro do app em Configurações → Excluir conta.

O app é gratuito, sem anúncios e sem compras no app.
```

4. Clique em **Salvar → Adicionar para revisão → Enviar para revisão**.

---

## 6. Parte 3 — Depois que os apps forem aprovados

### 6.1 Ativar os botões de download no site (Landing)

Assim que o **App 1 (`Agenda de Boteco`)** aparecer publicado nas lojas:

1. Copie a URL da página do app na Google Play (`https://play.google.com/store/apps/details?id=com.agenda.boteco`).
2. Copie a URL da página do app na App Store (`https://apps.apple.com/br/app/id<SEU_APPLE_ID>`).
3. Peça para atualizar essas duas URLs no arquivo `packages/core/src/config/stores.ts` (hoje estão como `'#'`). Assim os botões "Baixar na App Store" e "Baixar no Google Play" da landing page passam a funcionar.

### 6.2 Ativar as atualizações 100% automáticas no GitHub (Teste Interno e Produção)

Depois do **1º envio manual** feito acima, o projeto já tem um robô configurado em `.github/workflows/deploy.yml` para **dois canais**:

- **`git push` em `alfa`:** envia automaticamente para **Google Play Teste Interno (`internal`)** e **Apple TestFlight**.
- **`git push` em `release`:** envia automaticamente para **Google Play Produção** e **Apple App Store**.

1. No GitHub do repositório → **Settings → Secrets and variables → Actions → Variables**, confirme os dois números de **Apple ID** anotados nos Passos 4.2 e 5.2:
   - `ASC_APP_ID` = Apple ID numérico do **Agenda de Boteco**
   - `ASC_APP_ID_CLIENT` = Apple ID numérico do **Bares - Agenda de Boteco**
2. A partir daí, para lançar novas versões no futuro:
   - Aumente o número da versão em `apps/mobile/package.json` (ou `apps/mobile-client/package.json`) e faça merge/push na branch `alfa` (Teste Interno) ou `release` (Produção).
   - Se a mudança for só de tela/JavaScript, o robô publica uma **atualização OTA** em poucos minutos (sem esperar revisão das lojas!).
   - Se houver mudança nativa (novo plugin ou ícone), o robô gera o build novo no EAS e já envia direto para as duas lojas.

### 6.3 Subir todas as 36 imagens e textos automaticamente com Fastlane

Depois de criar os 2 apps nas lojas (e fazer o 1º upload manual do `.aab` na Google Play), você **não precisa arrastar 36 arquivos nem copiar textos à mão**. O projeto já vem configurado em `fastlane/Fastfile`:

#### Google Play (Android)

```bash
export GOOGLE_PLAY_JSON_KEY_FILE="$HOME/caminho/para/play-service-account.json"

# App 1 (Agenda de Boteco)
fastlane android upload_consumer

# App 2 (Bares - Agenda de Boteco)
fastlane android upload_client

# Ou os dois de uma vez:
fastlane android upload_all
```

#### App Store Connect (iPhone e iPad)

```bash
export ASC_KEY_ID="SEU_KEY_ID"
export ASC_ISSUER_ID="SEU_ISSUER_ID"
export ASC_KEY_FILEPATH="$HOME/caminho/para/AuthKey_XXXXXXXXXX.p8"
export REVIEW_PHONE="+5548999999999"

# App 1 (Agenda de Boteco)
fastlane ios upload_consumer

# App 2 (Bares - Agenda de Boteco) — informe a conta demo criada no Passo 0.3B
export REVIEW_CLIENT_EMAIL="revisor-painel@inovacode.dev"
export REVIEW_CLIENT_PASSWORD="SENHA_DA_CONTA_DEMO"
fastlane ios upload_client
```

> O Fastlane sincroniza automaticamente as 36 imagens de `docs/store-assets/` antes de enviar e deixa `submit_for_review: false` no iOS para você conferir no painel antes de clicar em **Enviar para revisão**.

---

## 7. Checklist final antes de clicar em "Enviar para revisão"

- [ ] Os 5 links do site (`/app/privacy`, `/app/delete-account`, `/client/privacy`, `/client/delete-account`, `/support`) abrem sem erro no navegador.
- [ ] OTP de teste `teste@gmail.com` → `123456` configurado no **Supabase de produção** (App 1).
- [ ] Conta de demonstração do **Painel** criada no **Supabase de produção**, com estabelecimento e 1–2 eventos cadastrados (App 2).
- [ ] Arquivo `google-services.json` enviado para o EAS do App 2 (`GOOGLE_SERVICES_JSON`, visibilidade `secret`).
- [ ] Builds `.aab` e `.ipa` gerados com `--profile production` (apontando para o banco de **produção**, nunca com dados vazios).
- [ ] Testou os 2 apps em celular real (login, navegação, fotos, mapa no App 1, exclusão de conta funcionando).
- [ ] Todas as imagens importadas de `docs/store-assets/` (ícone 512, destaque 1024×500, 4 telas celular, 4 telas tablet, 4 telas iPhone 6.9" e 4 telas iPad 13").
- [ ] Classificação etária 18+ / 17+ marcada com honestidade (referência a bares/álcool).
- [ ] `ASC_APP_ID` e `ASC_APP_ID_CLIENT` salvos no GitHub Variables para os próximos deploys.

---

## 8. E se a Apple ou o Google rejeitarem? (Os 5 casos mais comuns)

| Motivo da rejeição | Por que acontece | Como resolver rápido |
| :--- | :--- | :--- |
| **"App incompleto / tela vazia"** | O build apontou para um banco sem cidades ou eventos cadastrados. | Cadastre pelo menos 1 cidade com bares e eventos publicados no Supabase de produção e responda ao revisor pedindo nova análise. |
| **"Não consegui fazer login"** | Faltou cadastrar o OTP `teste@gmail.com` → `123456` ou a conta de teste do Painel expirou/foi apagada por um revisor anterior. | Recrie a conta de teste no Supabase de produção (Passo 0.3) e responda na aba de revisão com as credenciais ativas. |
| **"Falta Sign in with Apple"** | Botão "Continuar com Apple" não apareceu ou a capability não está ligada no Apple Developer. | Confirme que **Sign in with Apple** está ativo no Identifier do app em `developer.apple.com` e gere novo build iOS. |
| **"Faltam capturas de tela de iPad"** | `supportsTablet: true` exige imagens no tamanho 13". | Importe os 4 arquivos prontos da pasta `app-store/ipad-13/` do respectivo app. |
| **"Dados declarados não batem com o app"** | Faltou declarar PostHog (`Crash Data` / `Product Interaction`), Push (`Device ID` no Painel) ou `Precise Location` (no App 1). | Revise a tabela de **Segurança dos dados / App Privacy** das Seções 4 e 5 e deixe exatamente igual ao quadro deste guia. |
