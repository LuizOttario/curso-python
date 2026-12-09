-- Exercício 23. Execute antes o 00_esquema.sql.
USE curso_sql;

-- 1. Insira 5 usuários. (As senhas são textos fictícios, não hashes reais.)
INSERT INTO users (first_name, last_name, email, password_hash, salary) VALUES
  ('Luiz', 'Aguiar', 'luiz@example.com', 'hash_ficticio', 5500.00),
  ('Maria', 'Silva', 'maria@example.com', 'hash_ficticio', 7200.50),
  ('João', 'Souza', 'joao@example.com', 'hash_ficticio', 3100.00),
  ('Helena', 'Costa', 'helena@example.com', 'hash_ficticio', 9800.00),
  ('Pedro', 'Lima', 'pedro@example.com', 'hash_ficticio', NULL);

-- 2. Insira 5 perfis. O SELECT evita depender de ids fixos.
INSERT INTO profiles (bio, description, user_id)
SELECT CONCAT('Bio de ', first_name), CONCAT('Perfil de ', first_name, ' ', last_name), id
FROM users
ORDER BY id;

-- 3. Insira permissões e ligue aos usuários.
INSERT INTO roles (name) VALUES ('admin'), ('editor'), ('leitor');

INSERT INTO users_roles (user_id, role_id)
SELECT u.id, r.id
FROM users AS u
INNER JOIN roles AS r
  ON (u.email = 'luiz@example.com' AND r.name IN ('admin', 'editor'))
  OR (u.email = 'maria@example.com' AND r.name = 'editor')
  OR (u.email = 'joao@example.com' AND r.name = 'leitor')
  OR (u.email = 'helena@example.com' AND r.name IN ('admin', 'editor', 'leitor'))
  OR (u.email = 'pedro@example.com' AND r.name = 'leitor');

-- 4. Selecione os 5 últimos usuários em ordem decrescente de id.
SELECT id, first_name, email FROM users ORDER BY id DESC LIMIT 5;

-- 5. Atualize o último usuário inserido.
UPDATE users SET salary = 4000.00 ORDER BY id DESC LIMIT 1;

-- 6. Remova uma permissão de algum usuário.
DELETE FROM users_roles
WHERE user_id = (SELECT id FROM users WHERE email = 'luiz@example.com')
  AND role_id = (SELECT id FROM roles WHERE name = 'editor');

-- 7. Remova um usuário que tem perfil e permissões.
--    O ON DELETE CASCADE apaga junto o perfil e as ligações em users_roles.
DELETE FROM users WHERE email = 'joao@example.com';

SELECT
  (SELECT COUNT(*) FROM users) AS usuarios,
  (SELECT COUNT(*) FROM profiles) AS perfis,
  (SELECT COUNT(*) FROM users_roles) AS permissoes;

-- 8. Selecione usuários com seus perfis e permissões.
SELECT u.id, u.first_name, p.bio, r.name AS permissao
FROM users AS u
INNER JOIN profiles AS p ON p.user_id = u.id
INNER JOIN users_roles AS ur ON ur.user_id = u.id
INNER JOIN roles AS r ON r.id = ur.role_id
ORDER BY u.id, r.name;

-- 9. O mesmo, ordenando por salário decrescente.
SELECT u.id, u.first_name, u.salary, p.bio, r.name AS permissao
FROM users AS u
INNER JOIN profiles AS p ON p.user_id = u.id
INNER JOIN users_roles AS ur ON ur.user_id = u.id
INNER JOIN roles AS r ON r.id = ur.role_id
ORDER BY u.salary DESC, u.first_name, r.name;
