# SQL com MySQL

| Arquivo | Conteúdo |
|---|---|
| `00_esquema.sql` | banco e tabelas `users`, `profiles`, `roles` e `users_roles` |
| `23_exercicios.sql` | exercício 23: inserir, atualizar, apagar e juntar dados |
| `47_consultas_extras.sql` | exercício 47: filtros, agregações, JOINs e view |

## Como rodar

Com um servidor MySQL 8, execute nesta ordem. Cada comando pede a senha do `root`:

```bash
mysql -u root -p < 00_esquema.sql
mysql -u root -p -t < 23_exercicios.sql
mysql -u root -p -t < 47_consultas_extras.sql
```

Os arquivos usam um banco próprio, `curso_sql`. Para recomeçar, rode o `00_esquema.sql` de novo.
