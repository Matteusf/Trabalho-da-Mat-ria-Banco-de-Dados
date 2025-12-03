-- Criação do Banco de Dados
CREATE DATABASE IF NOT EXISTS pacientes;
USE pacientes;

-- Tabela Plano de Saúde
CREATE TABLE IF NOT EXISTS planosaude (
    codPlano INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL
);

-- Tabela Especialidade
CREATE TABLE IF NOT EXISTS especialidade (
    codespec INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL
);

-- Tabela Médico
CREATE TABLE IF NOT EXISTS medico (
    codmed INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    CRM VARCHAR(20) NOT NULL,
    codespec INT,
    FOREIGN KEY (codespec) REFERENCES especialidade(codespec)
);

-- Tabela Paciente
CREATE TABLE IF NOT EXISTS paciente (
    codpac INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    cpf VARCHAR(14) NOT NULL,
    dataNasc DATE NOT NULL,
    codPlano INT,
    FOREIGN KEY (codPlano) REFERENCES planosaude(codPlano)
);

-- Tabela Consulta (Conforme seu diagrama, embora não usada no código atual, é bom ter no banco)
CREATE TABLE IF NOT EXISTS consulta (
    codcons INT AUTO_INCREMENT PRIMARY KEY,
    data DATE NOT NULL,
    hora TIME NOT NULL,
    compareceu BOOLEAN DEFAULT FALSE,
    codpac INT,
    codmed INT,
    FOREIGN KEY (codpac) REFERENCES paciente(codpac),
    FOREIGN KEY (codmed) REFERENCES medico(codmed)
);

-- Dados Fictícios (Necessário para o trabalho)
INSERT INTO planosaude (nome) VALUES ('Unimed'), ('Bradesco Saúde'), ('Amil');
INSERT INTO especialidade (nome) VALUES ('Cardiologia'), ('Ortopedia'), ('Pediatria');