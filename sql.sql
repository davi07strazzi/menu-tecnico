CREATE DATABASE IF NOT EXISTS helpdesk;
USE helpdesk;

CREATE TABLE IF NOT EXISTS tecnicos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS chamados (
    id INT AUTO_INCREMENT PRIMARY KEY,
    equipamento VARCHAR(100) NOT NULL,
    problema TEXT NOT NULL,
    nivel ENUM('Baixo', 'Médio', 'Alto', 'Crítico') NOT NULL,
    tecnico_id INT,
    status ENUM('Aberto', 'Finalizado') DEFAULT 'Aberto',
    data_abertura DATETIME DEFAULT CURRENT_TIMESTAMP,
    data_fechamento DATETIME NULL,
    FOREIGN KEY (tecnico_id) REFERENCES tecnicos(id)
);

-- Inserir alguns técnicos de exemplo
INSERT INTO tecnicos (nome) VALUES 
('João Silva'),
('Maria Oliveira'),
('Pedro Santos'),
('Ana Costa');