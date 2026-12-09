-- Exercício 47. Execute antes o 00_esquema.sql e o 23_exercicios.sql.
USE curso_sql;

-- Um usuário sem perfil nem permissões e uma permissão sem usuários,
-- para que INNER, LEFT e RIGHT JOIN tenham resultados diferentes.
INSERT INTO users (first_name, last_name, email, password_hash, salary) VALUES
  ('Ana', 'Rocha', 'ana@example.com', 'hash_ficticio', 2500.00);
INSERT INTO roles (name) VALUES ('visitante');

-- 1. WHERE com BETWEEN, IN, LIKE e operadores lógicos.
SELECT first_name, salary FROM users WHERE salary BETWEEN 3000 AND 8000;

SELECT first_name, last_name FROM users WHERE first_name IN ('Luiz', 'Maria', 'Ana');

SELECT first_name, email FROM users WHERE first_name LIKE '%a';

SELECT first_name, salary FROM users
WHERE (salary > 5000 OR salary IS NULL) AND NOT last_name = 'Silva';

-- 2. GROUP BY com funções de agregação e HAVING.
SELECT
  COUNT(*) AS usuarios,
  SUM(salary) AS soma,
  ROUND(AVG(salary), 2) AS media,
  MAX(salary) AS maior,
  MIN(salary) AS menor
FROM users;

SELECT u.first_name, COUNT(*) AS permissoes
FROM users AS u
INNER JOIN users_roles AS ur ON ur.user_id = u.id
GROUP BY u.id, u.first_name
HAVING COUNT(*) > 1;

-- 3. Compare os JOINs.
-- INNER: só usuários que têm permissão (a Ana não aparece).
SELECT u.first_name, r.name
FROM users AS u
INNER JOIN users_roles AS ur ON ur.user_id = u.id
INNER JOIN roles AS r ON r.id = ur.role_id;

-- LEFT: todos os usuários (a Ana aparece com NULL).
SELECT u.first_name, r.name
FROM users AS u
LEFT JOIN users_roles AS ur ON ur.user_id = u.id
LEFT JOIN roles AS r ON r.id = ur.role_id;

-- RIGHT: todas as permissões (visitante aparece com NULL).
SELECT u.first_name, r.name
FROM users AS u
INNER JOIN users_roles AS ur ON ur.user_id = u.id
RIGHT JOIN roles AS r ON r.id = ur.role_id;

-- 4. UPDATE e DELETE com JOIN.
-- Aumento de 10% para quem é admin.
UPDATE users AS u
INNER JOIN users_roles AS ur ON ur.user_id = u.id
INNER JOIN roles AS r ON r.id = ur.role_id
SET u.salary = u.salary * 1.10
WHERE r.name = 'admin';

-- Remove a permissão de leitor de quem ganha mais de 9000.
DELETE ur
FROM users_roles AS ur
INNER JOIN users AS u ON u.id = ur.user_id
INNER JOIN roles AS r ON r.id = ur.role_id
WHERE r.name = 'leitor' AND u.salary > 9000;

-- 5. View e subconsulta.
CREATE OR REPLACE VIEW usuarios_com_permissoes AS
SELECT
  u.id,
  CONCAT(u.first_name, ' ', u.last_name) AS nome,
  u.salary,
  GROUP_CONCAT(r.name ORDER BY r.name SEPARATOR ', ') AS permissoes
FROM users AS u
LEFT JOIN users_roles AS ur ON ur.user_id = u.id
LEFT JOIN roles AS r ON r.id = ur.role_id
GROUP BY u.id, u.first_name, u.last_name, u.salary;

SELECT * FROM usuarios_com_permissoes ORDER BY nome;

-- Usuários que ganham mais que a média.
SELECT first_name, salary FROM users
WHERE salary > (SELECT AVG(salary) FROM users)
ORDER BY salary DESC;
