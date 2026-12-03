# Rota — Transpetro 2026

Plataforma de estudo independente para Administração e Controle, com 15 disciplinas (13 específicas, Português e Matemática), 76 aulas, 150 fichas conceituais, 300 questões autorais, flashcards, revisão de erros e 6 simuladores.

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
