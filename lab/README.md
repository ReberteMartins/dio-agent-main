# Laboratório local — SQL Injection

Este laboratório demonstra uma consulta vulnerável e a correção com parâmetros. Use apenas localmente e com dados fictícios.

## Executar

```bash
python app_vulnerable.py
python app_secure.py
```

Credenciais fictícias sem risco: `alice` / `senha123`.

O exemplo usa SQLite em memória, cria uma tabela e um usuário de demonstração a cada execução. Não há servidor de rede nem dados persistidos.

## O que observar

- Na versão vulnerável, a entrada é concatenada diretamente à string SQL.
- Na versão corrigida, os valores são enviados em parâmetros separados da instrução.
- A correção principal é parametrizar a consulta; não confiar em filtros manuais de caracteres.

Este código é didático e não deve ser reutilizado como autenticação de produção. Sistemas reais precisam de hashing de senhas (Argon2id/bcrypt/scrypt), gestão de sessão, limitação de tentativas e outros controles.
