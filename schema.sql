-- ============================================================
-- Tabela de contatos para o desafio
-- Rode este script no Supabase: SQL Editor > New query > Run
-- ============================================================

create table if not exists public.contatos (
    id          bigint generated always as identity primary key,
    nome        text not null,
    telefone    text not null,        -- formato internacional, ex: 5511999999999
    ativo       boolean not null default true,
    criado_em   timestamptz not null default now()
);

-- Dados de exemplo (troque pelos seus numeros reais de teste)
insert into public.contatos (nome, telefone) values
    ('Maria',  '5511999999991'),
    ('Joao',   '5511999999992'),
    ('Ana',    '5511999999993');
