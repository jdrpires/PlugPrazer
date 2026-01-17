# PlugPrazer API - Documentação

## Base URL
```
http://localhost:8000
```

## Autenticação

Todas as rotas protegidas requerem um token JWT no header:
```
Authorization: Bearer <access_token>
```

---

## 🔐 Autenticação

### POST /auth/register
Cadastrar novo usuário

**Body:**
```json
{
  "name": "João Silva",
  "email": "joao@example.com",
  "password": "senha123",
  "phone": "11999999999",
  "role": "CUSTOMER",
  "accepted_terms_version": "1.0"
}
```

**Response:** `201 Created`
```json
{
  "id": "uuid",
  "name": "João Silva",
  "email": "joao@example.com",
  "role": "CUSTOMER",
  "is_active": true,
  "created_at": "2024-01-17T12:00:00"
}
```

---

### POST /auth/login
Fazer login

**Body:**
```json
{
  "email": "joao@example.com",
  "password": "senha123"
}
```

**Response:** `200 OK`
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "token_type": "bearer"
}
```

---

### GET /auth/me
Obter dados do usuário logado

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:** `200 OK`
```json
{
  "id": "uuid",
  "name": "João Silva",
  "email": "joao@example.com",
  "role": "CUSTOMER",
  "is_active": true,
  "accepted_terms_version": "1.0",
  "accepted_terms_at": "2024-01-17T12:00:00",
  "created_at": "2024-01-17T12:00:00"
}
```

---

## 📊 Estrutura de Dados

### User Roles
- `ADMIN` - Administrador do sistema
- `SELLER` - Vendedor/Lojista
- `CUSTOMER` - Cliente

### Order Status
- `CREATED` - Pedido criado
- `PAID` - Pago
- `CANCELLED` - Cancelado
- `SHIPPED` - Enviado
- `DELIVERED` - Entregue

### Payment Status
- `PENDING` - Pendente
- `PAID` - Pago
- `FAILED` - Falhou

### Payout Status
- `PENDING` - Pendente
- `APPROVED` - Aprovado
- `REJECTED` - Rejeitado
- `PAID` - Pago

---

## 🧮 Cálculo de Taxas

### Fórmula de Taxa de Manutenção
```
taxa_manutencao = (valor_total * maintenance_fee_bps) / 10000
```

Exemplo: R$ 100,00 com plano Bronze (6,5%)
```
taxa = (10000 * 650) / 10000 = 650 centavos = R$ 6,50
```

### Fórmula de Taxa de Destaque
```
taxa_destaque = min((valor_total * highlight_bps) / 10000, cap_cents)
```

Exemplo: R$ 100,00 com destaque 2% (teto R$ 10)
```
taxa = min((10000 * 200) / 10000, 1000) = min(200, 1000) = 200 centavos = R$ 2,00
```

### Valor Líquido do Vendedor
```
valor_liquido = valor_total - taxa_manutencao - taxa_destaque
```

---

## 🗄️ Modelos de Dados

### User
```python
{
  "id": UUID,
  "name": str,
  "email": str,
  "phone": str | null,
  "role": UserRole,
  "is_active": bool,
  "accepted_terms_version": str | null,
  "accepted_terms_at": datetime | null,
  "created_at": datetime,
  "updated_at": datetime
}
```

### Store
```python
{
  "id": UUID,
  "owner_user_id": UUID | null,
  "type": StoreType,
  "name": str,
  "slug": str,
  "logo_url": str | null,
  "description": str | null,
  "plan_id": UUID | null,
  "plan_status": PlanStatus,
  "created_at": datetime,
  "updated_at": datetime
}
```

### Plan
```python
{
  "id": UUID,
  "name": str,
  "monthly_price_cents": int,
  "product_limit": int | null,
  "maintenance_fee_bps": int,
  "priority_rank": int,
  "is_active": bool
}
```

### Product
```python
{
  "id": UUID,
  "store_id": UUID,
  "title": str,
  "description": str | null,
  "price_cents": int,
  "stock_qty": int,
  "category_id": UUID | null,
  "is_active": bool,
  "created_at": datetime,
  "updated_at": datetime
}
```

---

## 🔒 Permissões (RBAC)

### ADMIN
- Acesso total ao sistema
- Gerenciar usuários, lojas, produtos
- Aprovar/rejeitar saques
- Configurar planos e taxas
- Ver relatórios e analytics

### SELLER
- Criar e gerenciar própria loja
- CRUD de produtos da loja
- Ver pedidos da loja
- Consultar carteira e extrato
- Solicitar saques
- Contratar planos e destaques

### CUSTOMER
- Navegar produtos
- Adicionar ao carrinho
- Fazer pedidos
- Ver histórico de compras

---

## 📝 Notas de Implementação

### Basis Points (BPS)
- 1 BPS = 0.01%
- 100 BPS = 1%
- 650 BPS = 6.5%
- 10000 BPS = 100%

### Valores em Centavos
Todos os valores monetários são armazenados em centavos:
- R$ 1,00 = 100 centavos
- R$ 10,50 = 1050 centavos
- R$ 100,00 = 10000 centavos

### Timestamps
Todos os timestamps são em UTC (datetime.utcnow())

---

## 🚀 Próximas Rotas a Implementar

### Marketplace
- `GET /categories` - Listar categorias
- `GET /products` - Listar produtos com filtros
- `GET /products/{id}` - Detalhes do produto
- `GET /stores/{slug}` - Página pública da loja

### Seller
- `GET /seller/store` - Dados da loja
- `POST /seller/store` - Criar/atualizar loja
- `POST /seller/products` - Cadastrar produto
- `GET /seller/wallet` - Saldo da carteira
- `POST /seller/payout-requests` - Solicitar saque

### Admin
- `GET /admin/dashboard` - Dashboard
- `GET /admin/payout-requests` - Listar saques
- `POST /admin/payout-requests/{id}/approve` - Aprovar saque

---

**Documentação interativa disponível em:** http://localhost:8000/docs
