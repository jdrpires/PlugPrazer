# PlugPrazer - Marketplace de Produtos Eróticos (MVP)

⚠️ **CONTEÚDO ADULTO - SOMENTE PARA MAIORES DE 18 ANOS**

Sistema completo de marketplace para venda de produtos eróticos, com backend FastAPI, frontend React, PostgreSQL e Docker.

## 🚀 Tecnologias

- **Backend**: Python 3.11 + FastAPI
- **Frontend**: React 18 + Vite
- **Banco de Dados**: PostgreSQL 15
- **Infraestrutura**: Docker + Docker Compose
- **Autenticação**: JWT (access + refresh tokens)
- **Migrations**: Alembic

## 📋 Funcionalidades Implementadas

### ✅ Core MVP
- Sistema de autenticação completo (JWT)
- RBAC (Admin, Vendedor, Cliente)
- Age Gate (confirmação 18+)
- Estrutura de banco de dados completa
- Migrations e Seeds automáticos
- Docker com persistência de dados

### 🏗️ Estrutura do Banco
- **Usuários**: Autenticação e perfis de acesso
- **Lojas**: Cadastro de vendedores e loja oficial
- **Planos**: Bronze, Prata, Ouro, Platinum
- **Produtos**: Catálogo com categorias
- **Destaques**: Sistema de anúncios destacados
- **Pedidos**: Gestão de vendas
- **Carteira**: Ledger interno para vendedores
- **Saques**: Solicitações de payout
- **Configurações**: Parâmetros administrativos

### 📊 Planos de Vendedor

| Plano | Mensalidade | Limite Produtos | Taxa Manutenção | Prioridade |
|-------|-------------|-----------------|-----------------|------------|
| Bronze | R$ 9,90 | 40 | 6,5% | 1 |
| Prata | R$ 14,90 | 70 | 5,95% | 2 |
| Ouro | R$ 19,90 | 100 | 5,5% | 3 |
| Platinum | R$ 29,90 | Ilimitado | 4,95% | 4 |

### 💰 Sistema de Taxas
- **Taxa de Manutenção**: Varia por plano (4,95% a 6,5%)
- **Destaque por Anúncio**: 2% com teto de R$ 10
- **Pacote de Destaque**: 1,5% com teto de R$ 9 (próximos 10 produtos)
- **Carteira Interna**: Saldo calculado via ledger
- **Saque Mínimo**: R$ 50 (configurável)

## 🛠️ Instalação e Execução

### Pré-requisitos
- Docker
- Docker Compose
- Git

### 1. Clone o repositório
```bash
cd /Users/kaioberlt/Projetos/plugZone
```

### 2. Configure as variáveis de ambiente
```bash
cp .env.example .env
```

Edite o arquivo `.env` se necessário (valores padrão já funcionam).

### 3. Inicie o sistema
```bash
docker compose up --build
```

Aguarde alguns minutos para:
- Build das imagens
- Inicialização do PostgreSQL
- Execução das migrations
- Seed do banco de dados
- Inicialização dos serviços

### 4. Acesse o sistema

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **Documentação API**: http://localhost:8000/docs
- **Banco de Dados**: localhost:5432

## 👥 Contas de Teste

Após o seed, as seguintes contas estarão disponíveis:

| Perfil | Email | Senha | Descrição |
|--------|-------|-------|-----------|
| Admin | admin@plugprazer.com | admin123 | Acesso total ao sistema |
| Vendedor | vendedor@test.com | vendedor123 | Gerenciar loja e produtos |
| Cliente | cliente@test.com | cliente123 | Navegar e comprar |

## 📁 Estrutura do Projeto

```
plugZone/
├── backend/
│   ├── alembic/              # Migrations
│   │   └── versions/
│   ├── app/
│   │   ├── models/           # Modelos SQLAlchemy
│   │   ├── routers/          # Endpoints da API
│   │   ├── schemas/          # Schemas Pydantic
│   │   ├── utils/            # Utilitários (auth, fees)
│   │   ├── config.py         # Configurações
│   │   ├── database.py       # Setup do banco
│   │   ├── dependencies.py   # Dependências FastAPI
│   │   └── main.py           # App principal
│   ├── seed.py               # Script de seed
│   ├── requirements.txt
│   ├── Dockerfile
│   └── alembic.ini
├── frontend/
│   ├── src/
│   │   ├── components/       # Componentes React
│   │   ├── context/          # Context API
│   │   ├── pages/            # Páginas
│   │   ├── services/         # API client
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── package.json
│   ├── vite.config.js
│   ├── Dockerfile
│   └── index.html
├── docker-compose.yml
├── .env.example
└── README.md
```

## 🗄️ Banco de Dados

### Migrations

Executar migrations manualmente:
```bash
docker compose exec backend alembic upgrade head
```

Criar nova migration:
```bash
docker compose exec backend alembic revision --autogenerate -m "description"
```

### Seed

Re-executar seed (limpa dados existentes):
```bash
docker compose exec backend python seed.py
```

### Acesso direto ao PostgreSQL
```bash
docker compose exec db psql -U plugprazer -d plugprazer
```

## 🔧 Comandos Úteis

### Parar os containers
```bash
docker compose down
```

### Parar e remover volumes (APAGA DADOS)
```bash
docker compose down -v
```

### Ver logs
```bash
docker compose logs -f
docker compose logs -f backend
docker compose logs -f frontend
```

### Rebuild completo
```bash
docker compose down
docker compose build --no-cache
docker compose up
```

### Executar testes (quando implementados)
```bash
docker compose exec backend pytest
```

## 📡 API Endpoints

### Autenticação
- `POST /auth/register` - Cadastro de usuário
- `POST /auth/login` - Login
- `GET /auth/me` - Dados do usuário logado

### Marketplace (a implementar)
- `GET /categories` - Listar categorias
- `GET /products` - Listar produtos (com filtros)
- `GET /products/{id}` - Detalhes do produto
- `GET /stores/{slug}` - Página pública da loja

### Vendedor (a implementar)
- `GET /seller/store` - Dados da loja
- `POST /seller/store` - Criar/atualizar loja
- `POST /seller/products` - Cadastrar produto
- `GET /seller/wallet` - Saldo da carteira
- `POST /seller/payout-requests` - Solicitar saque

### Admin (a implementar)
- `GET /admin/dashboard` - Dashboard
- `GET /admin/payout-requests` - Listar saques
- `POST /admin/payout-requests/{id}/approve` - Aprovar saque

Documentação completa: http://localhost:8000/docs

## 🧪 Testes

### Testes de Cálculo de Taxas

Criar arquivo `backend/tests/test_fees.py`:

```python
from app.utils.fees import calculate_maintenance_fee, calculate_highlight_fee, calculate_seller_net

def test_maintenance_fee():
    # 6.5% de R$ 100,00
    assert calculate_maintenance_fee(10000, 650) == 650
    
def test_highlight_fee():
    # 2% de R$ 100,00 = R$ 2,00 (abaixo do teto)
    assert calculate_highlight_fee(10000, 200, 1000) == 200
    # 2% de R$ 1000,00 = R$ 20,00 (acima do teto de R$ 10)
    assert calculate_highlight_fee(100000, 200, 1000) == 1000
    
def test_seller_net():
    assert calculate_seller_net(10000, 650, 200) == 9150
```

Executar:
```bash
docker compose exec backend pytest tests/
```

## 🔐 Segurança

- Senhas hasheadas com bcrypt
- JWT com expiração configurável
- CORS configurado
- Validação de inputs com Pydantic
- RBAC em todas as rotas protegidas
- Age Gate obrigatório

## 📝 Regras de Negócio

### Cálculo de Taxas por Venda

Para cada item vendido:

1. **Valor Bruto** = preço × quantidade
2. **Taxa de Manutenção** = valor bruto × (% do plano / 10000)
3. **Taxa de Destaque** = min(valor bruto × (% destaque / 10000), teto)
4. **Valor Líquido Vendedor** = valor bruto - taxa manutenção - taxa destaque

### Carteira Interna

- Cada venda gera crédito na carteira do vendedor
- Taxas são debitadas automaticamente
- Saldo = soma de todos os lançamentos (ledger)
- Saque mínimo configurável (padrão R$ 50)

### Destaques

- **Por Anúncio**: Aplica destaque a um produto específico
- **Pacote**: Próximos 10 produtos cadastrados recebem destaque
- Produtos destacados aparecem no carrossel da home
- Cobrança ocorre por venda (não antecipada)

### Ordenação da Vitrine

1. Produtos destacados (carrossel)
2. Lista principal ordenada por:
   - Prioridade do plano (Platinum > Ouro > Prata > Bronze)
   - Data de cadastro (mais novos primeiro)

## 🚧 Próximos Passos

### Fase 2 - Marketplace Completo
- [ ] CRUD completo de produtos
- [ ] Upload de imagens
- [ ] Filtros e busca avançada
- [ ] Carrinho de compras
- [ ] Checkout e pagamento simulado

### Fase 3 - Gestão de Vendas
- [ ] Painel do vendedor completo
- [ ] Gestão de pedidos
- [ ] Sistema de carteira e ledger
- [ ] Solicitação e aprovação de saques

### Fase 4 - Administração
- [ ] Dashboard administrativo
- [ ] Gestão de planos
- [ ] Moderação de conteúdo
- [ ] Relatórios e analytics

### Fase 5 - Produção
- [ ] Integração com gateway de pagamento real
- [ ] Upload de imagens para S3/CDN
- [ ] Rate limiting
- [ ] Logs estruturados
- [ ] Monitoramento
- [ ] Testes automatizados completos

## 🐛 Troubleshooting

### Erro de conexão com banco
```bash
# Verificar se o banco está rodando
docker compose ps

# Ver logs do banco
docker compose logs db

# Recriar o banco
docker compose down -v
docker compose up
```

### Migrations não executam
```bash
# Executar manualmente
docker compose exec backend alembic upgrade head
```

### Frontend não conecta no backend
- Verificar se `VITE_API_URL` está correto no `.env`
- Verificar se o backend está rodando: http://localhost:8000/health

### Porta já em uso
Edite o `docker-compose.yml` e altere as portas:
```yaml
ports:
  - "8001:8000"  # Backend
  - "3001:3000"  # Frontend
```

## 📄 Licença

Este é um projeto de demonstração/MVP. Uso comercial requer adaptações de segurança e compliance.

## ⚠️ Avisos Legais

- Sistema destinado exclusivamente para maiores de 18 anos
- Não comercializa conteúdo pornográfico, apenas produtos
- Implementar verificação de idade adequada em produção
- Seguir legislação local sobre comércio de produtos adultos
- Implementar políticas de privacidade e termos de uso completos

## 🤝 Suporte

Para dúvidas ou problemas:
1. Verifique a documentação da API: http://localhost:8000/docs
2. Consulte os logs: `docker compose logs -f`
3. Verifique as issues conhecidas neste README

---

**Desenvolvido como MVP funcional - Janeiro 2026**
