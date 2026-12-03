# Rota — Transpetro 2026

Plataforma de estudo independente para Administração e Controle: 13 disciplinas específicas, 68 aulas com definição, funcionamento, exemplo explicado, diferenças, mapa mental visual e recuperação ativa; 130 fichas conceituais, 260 questões autorais, flashcards, revisão de erros e 6 simuladores. Português e Matemática básica não são exibidos nesta edição. Matemática financeira integra o conteúdo específico.

As ampliações autorais ficam em `src/teaching.js`; o leitor e mapas fotográficos responsivos, em `src/lesson-reader.js`. `src/deep.txt` mantém as regras e fórmulas de revisão e `build-content.py` regenera os módulos básicos sem substituir o currículo curado. Os índices das 68 aulas específicas foram preservados para manter o progresso. O tema escuro é padrão para novos acessos, com texto branco. O tema claro continua selecionável.

Novos contextos visuais gerados: `public/assets/people.webp` (equipe e treinamento), `contracts.webp` (comparação de propostas e documentos) e `technology.webp` (estação de trabalho e segurança). Prompts: fotografia editorial de equipe de RH em escritório industrial; fotografia editorial de análise de contratos e compras; fotografia editorial de estação de trabalho e chave de segurança. Geração pelo recurso integrado, sem texto técnico incorporado às imagens. Conceitos dos mapas usam texto HTML acessível e independente da fotografia.

## Desenvolvimento

```sh
npm ci
npm test
npm run build
npx serve dist
```

O Netlify usa `npm test && npm run build`, pasta `dist`. O conteúdo está em `src/base.txt`, `src/deep.txt`, `src/traps.txt` e `src/cases.txt`; execute `python build-content.py` para regenerar a base de questões e aulas. O site não depende de chamadas a IA para funcionar.

## Instalação como aplicativo

O site é um PWA instalável. O manifesto, os ícones e o service worker são copiados de `public/` para `dist/` durante o build. O app pré-carrega a interface e as ilustrações para abrir sem internet; login e sincronização continuam dependendo de conexão. No Android e no computador, use **Instalar aplicativo** dentro da Rota. No iPhone, abra no Safari e use **Compartilhar > Adicionar à Tela de Início**.

## Autenticação e dados

O cliente Supabase está configurado para o projeto dedicado `zanppeatgoezatuknwyt`, com chave **publicável** (não é service role). O SQL versionado em `supabase/migrations` cria `academy_activity`, restringindo cada registro ao usuário autenticado via RLS. Sem login, o progresso fica no navegador. Ao entrar, estados locais e remotos são conciliados por item e data; novas ações são sincronizadas.

Para confirmação de cadastro e redefinição de senha, configure em Supabase > Authentication > URL Configuration o Site URL e a lista de redirecionamentos autorizados para o domínio Netlify publicado. Use o fluxo de e-mail padrão do Supabase (sujeito à confirmação e aos limites de envio do projeto). Nunca exponha a chave service_role.

## Conteúdo

O edital oficial e leis são vinculados na plataforma. A prova tem 40 questões específicas e 20 gerais (10 Português, 10 Matemática). Questões são inéditas, não oficiais. Os diagramas são didáticos; as ilustrações industriais são geradas e não representam uma instalação real. A revisão legal não substitui a leitura integral da legislação.
