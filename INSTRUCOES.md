Sistema de Gerenciamento Hospitalar - Hospital Raul Sertã

Este projeto é um sistema web para gerenciamento de pacientes, médicos e planos de saúde, desenvolvido em Python (Flask) com banco de dados MySQL.

1. Pré-requisitos

Para executar este sistema, você precisará ter instalado:

Python (versão 3.8 ou superior)

MySQL Server (ou XAMPP/WAMP)

Pip (gerenciador de pacotes do Python)

2. Instalação das Dependências

Abra o terminal na pasta raiz do projeto e execute o seguinte comando para instalar as bibliotecas necessárias:

pip install flask mysql-connector-python


3. Configuração do Banco de Dados

Abra seu cliente MySQL (Workbench, terminal ou phpMyAdmin).

Abra o arquivo database.sql fornecido neste pacote.

Execute todo o script SQL para criar o banco de dados pacientes e as tabelas necessárias, além de popular com dados fictícios.

Importante: Verifique o arquivo database.py na raiz do projeto. Certifique-se de que as credenciais (usuário e senha) correspondem às do seu banco de dados local.

Exemplo padrão no database.py:

user = "root"
password = ""  # Insira sua senha do MySQL aqui se houver


4. Executando a Aplicação

No terminal, certifique-se de estar na pasta do projeto.

Execute o comando:

python app.py


O terminal exibirá uma mensagem indicando que o servidor está rodando (geralmente em http://127.0.0.1:5000).

Abra seu navegador web e acesse o endereço indicado.

5. Estrutura de Arquivos

app.py: Arquivo principal da aplicação (rotas e lógica).

database.py: Configuração de conexão com o banco.

templates/: Pasta contendo os arquivos HTML.

static/: Pasta contendo arquivos CSS (estilo.css) e imagens.

Autores

Ana Clara Bezerra

Mariana Bernardes

Matteus Fermino da Costa
