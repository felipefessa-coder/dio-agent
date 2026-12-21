
# DIO Agent — Mentor de Análise de Vulnerabilidades

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Cybersecurity](https://img.shields.io/badge/Área-Cibersegurança-red)
![Status](https://img.shields.io/badge/Status-Em%20desenvolvimento-yellow)

## Sobre o projeto

Este projeto tem como objetivo especializar o DIO Agent para atuar como mentor educacional de cibersegurança, auxiliando estudantes na identificação, análise, documentação e correção de vulnerabilidades em aplicações.

A especialização foi desenvolvida por meio de uma nova skill, uma base de conhecimento e exemplos práticos em Python.

## Objetivos

- Desenvolver conhecimentos de análise de vulnerabilidades.
- Compreender riscos de segurança em aplicações.
- Identificar problemas em códigos.
- Avaliar impacto, probabilidade e severidade.
- Relacionar comportamentos ao MITRE ATT&CK quando aplicável.
- Recomendar correções e práticas de desenvolvimento seguro.

## Estrutura do projeto

```text
dio-agent-security/
├── agent/
│   ├── knowledge/
│   │   └── security-basics.md
│   └── persona.md
├── examples/
│   └── sql_injection/
│       ├── vulnerable.py
│       ├── fixed.py
│       └── test_sql_injection.py
├── reports/
│   └── sql-injection-analysis.md
├── skills/
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md
├── AGENTS.md
└── README.md
```

## Especialidade desenvolvida

### Análise de vulnerabilidades

A nova skill permite ao agente:

- Identificar vulnerabilidades em códigos e aplicações.
- Avaliar impacto e probabilidade.
- Classificar severidade.
- Relacionar técnicas ao MITRE ATT&CK.
- Recomendar correções.
- Orientar validações em ambientes autorizados.

## Demonstração prática: SQL Injection

O projeto apresenta duas implementações em Python:

**1. Código vulnerável**

`examples/sql_injection/vulnerable.py`

Demonstra o risco da concatenação direta de entradas em consultas SQL.

**2. Código corrigido**

`examples/sql_injection/fixed.py`

Utiliza consultas parametrizadas para impedir que entradas sejam interpretadas como comandos SQL.

**3. Testes automatizados**

`examples/sql_injection/test_sql_injection.py`

Contém testes para autenticação legítima, senha incorreta e rejeição de entradas maliciosas na versão corrigida.

> Os testes foram escritos, mas sua execução ainda precisa ser realizada em um ambiente Python.

## Relatório técnico

O relatório detalhado está disponível em:

`reports/sql-injection-analysis.md`

Ele apresenta identificação, evidências, impacto, probabilidade, severidade, referência MITRE ATT&CK, correção e plano de validação.

## Tecnologias e referências

- Python
- SQLite
- OWASP
- MITRE ATT&CK
- Desenvolvimento seguro
- Git e GitHub

## Segurança e responsabilidade

Este projeto possui finalidade educacional.

As demonstrações devem ser utilizadas exclusivamente em laboratórios, sistemas próprios ou ambientes com autorização expressa.

## Aprendizados

Durante o desenvolvimento, foram trabalhados conceitos de:

- Estruturação de projetos no GitHub.
- Criação de skills para agentes de IA.
- Documentação técnica.
- Identificação de SQL Injection.
- Consultas SQL parametrizadas.
- Testes automatizados em Python.
- Análise e mitigação de vulnerabilidades.

## Autor

Projeto desenvolvido como atividade prática de estudos em tecnologia e cibersegurança, utilizando como base o DIO Agent.

---

**Projeto educacional — DIO Agent Security**
