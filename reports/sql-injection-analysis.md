
# Relatório de Análise de Vulnerabilidade — SQL Injection

## 1. Identificação

- **Vulnerabilidade:** SQL Injection
- **Categoria:** Injeção de comandos SQL
- **Componente:** Sistema de autenticação em Python
- **Banco de dados:** SQLite
- **Ambiente:** Laboratório local e controlado
- **Arquivos analisados:**
  - `examples/sql_injection/vulnerable.py`
  - `examples/sql_injection/fixed.py`

## 2. Descrição técnica

A vulnerabilidade ocorre quando dados fornecidos pelo usuário são incorporados diretamente a uma instrução SQL por concatenação de strings.

Na implementação vulnerável, os valores de usuário e senha são inseridos diretamente na consulta.

Isso permite que entradas sejam interpretadas como parte da estrutura SQL, podendo alterar a lógica da consulta.

## 3. Evidência

Implementação vulnerável:

```python
query = (
    "SELECT * FROM users "
    f"WHERE username = '{username}' "
    f"AND password = '{password}'"
)
```

Implementação corrigida:

```python
query = """
    SELECT * FROM users
    WHERE username = ? AND password = ?
"""

cursor.execute(query, (username, password))
```

A versão corrigida utiliza parâmetros separados da instrução SQL.

## 4. Impacto

Em uma aplicação real, uma falha desse tipo pode permitir:

- Bypass de autenticação.
- Acesso indevido a informações.
- Consulta ou alteração não autorizada de dados.
- Comprometimento da confidencialidade e integridade.

Neste laboratório, o impacto está limitado ao banco SQLite temporário.

## 5. Probabilidade

**Classificação: Alta no cenário vulnerável.**

Justificativa: os campos de autenticação são controlados pelo usuário e incorporados diretamente à consulta SQL.

A probabilidade em produção dependeria de fatores como exposição da aplicação, controles adicionais e arquitetura do sistema.

## 6. Severidade

**Classificação preliminar: Alta.**

Justificativa: a falha pode comprometer o mecanismo de autenticação e permitir acesso indevido.

A classificação é qualitativa e didática. Uma avaliação definitiva exigiria contexto adicional e, quando apropriado, cálculo CVSS.

## 7. MITRE ATT&CK

- **Tática:** Initial Access.
- **Técnica:** T1190 — Exploit Public-Facing Application.
- **Relação:** aplicável como possível comportamento de exploração caso a aplicação vulnerável esteja exposta publicamente.

Referência: https://attack.mitre.org/techniques/T1190/

Observação: SQL Injection é uma vulnerabilidade de aplicação. O mapeamento MITRE descreve um possível comportamento adversário, não uma equivalência automática entre a vulnerabilidade e a técnica.

## 8. Correção recomendada

- Utilizar consultas SQL parametrizadas.
- Nunca concatenar diretamente entradas do usuário em comandos SQL.
- Aplicar hash seguro às senhas, como Argon2id ou bcrypt.
- Aplicar princípio do menor privilégio ao usuário do banco.
- Implementar testes automatizados de segurança.
- Registrar eventos relevantes sem expor informações sensíveis.

## 9. Validação

Foram preparados testes automatizados em:

`examples/sql_injection/test_sql_injection.py`

Os testes verificam:

- Autenticação com credenciais válidas.
- Rejeição de senhas incorretas.
- Rejeição de tentativa de SQL Injection na versão corrigida.

**Status:** testes escritos, aguardando execução em ambiente Python.

Não considerar a correção validada até que os testes sejam efetivamente executados.

## 10. Conclusão

A análise demonstra como a concatenação direta de entradas em consultas SQL pode introduzir vulnerabilidades graves.

A utilização de consultas parametrizadas reduz esse risco ao separar dados da estrutura da instrução SQL.

O projeto apresenta uma demonstração educacional, uma implementação corrigida e testes automatizados para apoiar o aprendizado de desenvolvimento seguro.
