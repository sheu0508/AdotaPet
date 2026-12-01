AdotaPet — O Desafio da Adoção Responsável

1. Sobre o projeto

O AdotaPet é uma plataforma desenvolvida com o objetivo de facilitar e incentivar a adoção responsável de animais.

O sistema busca aproximar pessoas interessadas em adotar de organizações e responsáveis pelos animais, centralizando informações dos animais disponíveis para adoção e facilitando o contato entre as partes.

O projeto foi desenvolvido como atividade final da disciplina de Engenharia de Software II, do curso de Bacharelado em Sistemas de Informação da UFPI — Campus Senador Helvídio Nunes de Barros.

2. Principais funcionalidades

O sistema possui funcionalidades relacionadas à adoção responsável, incluindo:

* Cadastro e autenticação de usuários;
* Cadastro de animais;
* Visualização de animais disponíveis para adoção;
* Busca e filtragem de animais;
* Visualização das informações dos animais;
* Demonstração de interesse na adoção por meio da opção “Quero Adotar”;
* Gerenciamento do status dos animais;
* Favoritos;
* Comunicação entre usuários por meio de mensagens;
* Upload de imagens dos animais;
* Validação de dados e tratamento de erros.

3. Tecnologias utilizadas

Front-end

* React
* TypeScript
* Vite

Back-end

* Python
* FastAPI
* SQLAlchemy
* PostgreSQL

Outras tecnologias

* Git e GitHub para controle de versão;
* JWT para autenticação;
* Testes automatizados para verificação das funcionalidades.

4. Arquitetura

O projeto utiliza uma arquitetura organizada em camadas, buscando separar as responsabilidades do sistema.

A comunicação ocorre por meio de uma API REST:

Front-end
    ↓
API REST / FastAPI
    ↓
Rotas e controladores
    ↓
Serviços / Regras de negócio
    ↓
Persistência de dados
    ↓
PostgreSQL

Essa organização facilita a manutenção, a compreensão e a evolução do sistema.

5. Banco de dados

O sistema utiliza o PostgreSQL para persistência dos dados.

Entre as principais informações persistidas estão:

* Usuários;
* Animais;
* Solicitações de adoção;
* Favoritos;
* Imagens;
* Mensagens.

6. Como executar o projeto

Pré-requisitos

É necessário ter instalado:

* Python;
* Node.js e npm;
* PostgreSQL;
* Git.

Back-end

Entre na pasta do back-end:

cd backend

Crie o ambiente virtual:

py -3.13 -m venv .venv

Ative o ambiente virtual no Windows:

.venv\Scripts\activate

Instale as dependências:

pip install -r requirements.txt

Configure o banco de dados PostgreSQL e as variáveis de ambiente necessárias.

Depois, execute:

python seed.py

Inicie a API:

uvicorn app.main:app --reload --port 3333

A API ficará disponível em:

http://localhost:3333

A documentação da API pode ser acessada em:

http://localhost:3333/docs

Front-end

Em outro terminal, entre na pasta do front-end:

cd FRONT-END

Instale as dependências:

npm install

Execute o projeto:

npm run dev

O front-end ficará disponível no endereço informado pelo Vite, normalmente:

http://localhost:5173

7. Testes
O projeto possui testes automatizados para verificar funcionalidades do back-end.
Os testes podem ser executados conforme a configuração presente no projeto.
8. Controle de versão
O projeto utiliza Git para controle de versão e GitHub para armazenamento do repositório.
O histórico de commits permite acompanhar a evolução do desenvolvimento do sistema.
9. Limitações atuais
O projeto apresenta uma implementação das principais funcionalidades definidas para o escopo da atividade final. Algumas funcionalidades inicialmente previstas podem não estar completamente implementadas nesta versão.
10. Possíveis evoluções
Como trabalhos futuros, podem ser consideradas:
* Ampliação das funcionalidades de comunicação;
* Melhorias na experiência do usuário;
* Ampliação dos filtros de busca;
* Melhorias no gerenciamento das adoções;
* Inclusão de novas funcionalidades relacionadas ao acompanhamento pós-adoção.
* 
11. Integrantes

- Matheus Fortes
- Maria Kauanny