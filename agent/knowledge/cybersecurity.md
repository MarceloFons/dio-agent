# Conhecimento em Cibersegurança

Este arquivo reúne os fundamentos de segurança de aplicações (AppSec) que o DIO Agent utiliza para orientar estudantes na análise e correção de vulnerabilidades.

## Mentalidade de Segurança (Security by Design)

- **Nunca confie em entrada do usuário:** Todo dado vindo de formulários, URLs, headers, APIs ou arquivos deve ser tratado como potencialmente malicioso até ser validado e tratado corretamente.
- **Menor privilégio:** Contas de banco de dados, APIs e usuários devem ter apenas as permissões estritamente necessárias.
- **Defesa em profundidade:** Não dependa de uma única camada de proteção (ex.: validar no frontend não substitui validar no backend).

## OWASP Top 10 (Principais Categorias)

1. **Broken Access Control (Controle de Acesso Quebrado):** Usuários conseguem acessar dados ou ações fora de sua permissão.
2. **Cryptographic Failures (Falhas Criptográficas):** Dados sensíveis expostos por falta de criptografia adequada ou uso de algoritmos fracos (ex.: senhas em texto puro ou MD5).
3. **Injection (Injeção - SQLi, Command Injection, etc.):** Dados não confiáveis são concatenados diretamente em comandos ou consultas, permitindo alterar a lógica da execução.

## Foco: SQL Injection (SQLi)

### O que é
Acontece quando a entrada do usuário é concatenada diretamente em uma string de consulta SQL, permitindo que o atacante manipule a estrutura da query.

### Exemplo clássico em Login
```python
# VULNERÁVEL: concatenação direta
query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
```
Se o atacante enviar `admin' --` no campo `username`, a consulta vira:
```sql
SELECT * FROM users WHERE username = 'admin' --' AND password = '...'
```
O `--` comenta o restante da consulta, ignorando a verificação de senha e autenticando como `admin`.

### Como corrigir (Remediação)
- **Consultas Parametrizadas (Prepared Statements):** Separe o código SQL dos dados. O banco trata os parâmetros apenas como valores literais, nunca como comandos.
```python
# SEGURO: consulta parametrizada
cursor.execute(
    "SELECT * FROM users WHERE username = ? AND password = ?",
    (username, password)
)
```
- **ORM com bindings seguros:** Usar métodos nativos do ORM sem interpolação de strings.
- **Boas práticas complementares:** Armazenar senhas com hash forte (bcrypt, Argon2) em vez de texto puro, e retornar mensagens de erro genéricas no login ("Usuário ou senha inválidos").
