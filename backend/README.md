# AdotaPet — Backend Python

Backend refeito a partir do projeto original da disciplina, mantendo a proposta, a arquitetura em camadas, a API REST, o PostgreSQL e os contratos consumidos pelo frontend React.

## Tecnologias
- Python 3.13+
- FastAPI
- SQLAlchemy
- PostgreSQL
- PyJWT
- pytest

## Estrutura
```text
backend/
├── app/
│   ├── api/routes/        # endpoints HTTP
│   ├── core/              # configuração e segurança
│   ├── db/                # conexão e base ORM
│   ├── models/            # entidades persistidas
│   ├── repositories/      # acesso a dados
│   ├── schemas/           # validação das entradas
│   └── services/          # regras de negócio
├── uploads/               # imagens e avatares
├── seed.py
├── requirements.txt
└── .env.example
```

## Instalação no Windows
1. Instale Python, PostgreSQL, VS Code, Git e Node.js (o Node é usado apenas pelo frontend React).
2. Crie no PostgreSQL um banco chamado `adotapet`.
3. Copie `.env.example` para `.env` e ajuste a senha do PostgreSQL.
4. No terminal dentro de `backend`:

```powershell
py -3.13 -m venv .venv
.venv\Scriptsctivate
python -m pip install --upgrade pip
pip install -r requirements.txt
python seed.py
uvicorn app.main:app --reload --port 3333
```

API: http://localhost:3333
Swagger: http://localhost:3333/docs

## Frontend
Em outro terminal:
```powershell
cd FRONT-END
npm install
npm run dev
```
Abra http://localhost:5173.

## Contas de teste
- Admin: `admin@adotapet.com` / `Admin@123`
- ONG: `amigos@adotapet.com` / `Ong@123`
- ONG: `patinhas@adotapet.com` / `Ong@123`
- Adotante: `joao@email.com` / `Joao@123`
- Adotante: `maria@email.com` / `Maria@123`

## Funcionalidades principais
1. Cadastro e autenticação de usuários.
2. Cadastro, consulta, edição e exclusão de animais.
3. Catálogo com busca por nome/raça e filtro por espécie.
4. Favoritos.
5. Solicitação, aprovação, rejeição e cancelamento de adoção.
6. Chat relacionado à solicitação de adoção.
7. Upload de imagens de animais e avatar.

## Testes
```powershell
pytest -q
```

## Observação para a apresentação
A arquitetura continua sendo **em camadas**: apresentação (React), API/rotas (FastAPI), serviços/regras de negócio, repositórios e persistência (SQLAlchemy/PostgreSQL). A troca de Node/TypeScript por Python é uma decisão tecnológica; ela não altera a proposta nem a arquitetura definida nas entregas anteriores.
