-- Cria o banco e as tabelas usadas nos exercícios 23 e 47.
-- Pode ser executado de novo: recria as tabelas do zero.

CREATE DATABASE IF NOT EXISTS curso_sql
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE curso_sql;

DROP TABLE IF EXISTS users_roles;
DROP TABLE IF EXISTS profiles;
DROP TABLE IF EXISTS roles;
DROP TABLE IF EXISTS users;

CREATE TABLE users (
  id INT UNSIGNED NOT NULL AUTO_INCREMENT,
  first_name VARCHAR(100) NOT NULL,
  last_name VARCHAR(100) NOT NULL,
  email VARCHAR(254) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  salary DECIMAL(10, 2) NULL,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (id)
);

-- Cada usuário tem no máximo um perfil (1 para 1).
CREATE TABLE profiles (
  id INT UNSIGNED NOT NULL AUTO_INCREMENT,
  bio TEXT NOT NULL,
  description VARCHAR(255) NULL,
  user_id INT UNSIGNED NOT NULL UNIQUE,
  PRIMARY KEY (id),
  FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE ON UPDATE CASCADE
);

CREATE TABLE roles (
  id INT UNSIGNED NOT NULL AUTO_INCREMENT,
  name VARCHAR(50) NOT NULL UNIQUE,
  PRIMARY KEY (id)
);

-- Tabela de junção (muitos para muitos).
CREATE TABLE users_roles (
  user_id INT UNSIGNED NOT NULL,
  role_id INT UNSIGNED NOT NULL,
  PRIMARY KEY (user_id, role_id),
  FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE ON UPDATE CASCADE,
  FOREIGN KEY (role_id) REFERENCES roles (id) ON DELETE CASCADE ON UPDATE CASCADE
);
