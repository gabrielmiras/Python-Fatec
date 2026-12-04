Sistema de Registro de Presença (Tkinter + MySQL)
Aplicação desktop em Python para registro de presença em eventos, utilizando interface gráfica em Tkinter e persistência de dados em banco de dados MySQL.

📌 Pré-requisitos e O que Baixar
Para executar este projeto na sua máquina, é necessário baixar e instalar os seguintes softwares e bibliotecas:

1. Python (Versão 3.8 ou superior)
O que baixar: Interpretador Python.

Onde baixar: python.org/downloads

Observação: Na instalação no Windows, marque a caixa "Add Python to PATH". O módulo tkinter já vem incluído por padrão no instalador do Python.

2. MySQL Server & MySQL Workbench
O que baixar: O servidor de banco de dados local e o gerenciador gráfico.

Onde baixar: dev.mysql.com/downloads/installer (MySQL Installer no Windows).

Componentes necessários:

MySQL Server (Servidor do banco de dados).

MySQL Workbench (Interface visual para consultar o banco e validar tabelas).

Observação: Guarde a senha definida para o usuário root durante o processo de instalação.

3. Biblioteca mysql-connector-python
O que baixar: Driver oficial de comunicação entre Python e MySQL.

Como instalar: Abra o terminal (Prompt de Comando, PowerShell ou Terminal da sua IDE) e rode o comando:

Bash
pip install mysql-connector-python


⚙️ Configuração Inicial
Antes de rodar o código, ajuste as credenciais de acesso ao MySQL no arquivo Python:

Abra o código da aplicação.

Localize o bloco de configuração DB_CONFIG:

Python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "SUA_SENHA_AQUI",  # Altere para a senha cadastrada no seu MySQL
    "database": "presencas_db"
}
Substitua "SUA_SENHA_AQUI" pela senha do seu usuário root do MySQL.

Nota: Não é necessário criar o banco de dados ou a tabela manualmente no MySQL Workbench. A função iniciar_banco() cria automaticamente o banco presencas_db e a tabela presencas na primeira execução.

🚀 Como Executar
Certifique-se de que o serviço do MySQL Server está em execução na máquina.

Execute o arquivo principal via linha de comando ou pela sua IDE (PyCharm / VS Code):

Bash
python presenca_evento.py
