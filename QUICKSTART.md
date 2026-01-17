# PlugPrazer - Guia Rápido de Inicialização

## 🚀 Start Rápido

```bash
# 1. Copiar variáveis de ambiente (já feito)
cp .env.example .env

# 2. Iniciar o sistema
docker compose up --build

# 3. Aguardar inicialização (2-3 minutos)
# O sistema irá:
# - Criar banco de dados
# - Executar migrations
# - Popular dados iniciais (seed)
# - Iniciar backend e frontend

# 4. Acessar
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# Documentação: http://localhost:8000/docs
```

## 👤 Contas de Teste

| Tipo | Email | Senha |
|------|-------|-------|
| Admin | admin@plugprazer.com | admin123 |
| Vendedor | vendedor@test.com | vendedor123 |
| Cliente | cliente@test.com | cliente123 |

## 📋 Checklist de Verificação

- [ ] Docker e Docker Compose instalados
- [ ] Portas 3000, 8000 e 5432 disponíveis
- [ ] Arquivo .env criado
- [ ] Executar `docker compose up --build`
- [ ] Aguardar mensagem "Database seeded successfully!"
- [ ] Acessar http://localhost:3000
- [ ] Aceitar Age Gate (18+)
- [ ] Fazer login com uma das contas de teste

## 🔧 Comandos Úteis

```bash
# Ver logs em tempo real
docker compose logs -f

# Parar sistema
docker compose down

# Reiniciar do zero (apaga dados)
docker compose down -v
docker compose up --build

# Acessar banco de dados
docker compose exec db psql -U plugprazer -d plugprazer

# Executar migrations manualmente
docker compose exec backend alembic upgrade head

# Re-executar seed
docker compose exec backend python seed.py
```

## 🐛 Problemas Comuns

### Porta já em uso
```bash
# Verificar processos usando as portas
lsof -i :3000
lsof -i :8000
lsof -i :5432

# Matar processo se necessário
kill -9 <PID>
```

### Banco não inicializa
```bash
# Ver logs do banco
docker compose logs db

# Recriar volumes
docker compose down -v
docker compose up
```

### Frontend não conecta
- Verificar se backend está rodando: http://localhost:8000/health
- Verificar variável VITE_API_URL no .env

## 📚 Próximos Passos

1. Explorar a documentação da API: http://localhost:8000/docs
2. Testar autenticação com as contas de teste
3. Verificar estrutura do banco de dados
4. Implementar funcionalidades adicionais conforme necessário

## 🎯 Status do MVP

### ✅ Implementado
- Autenticação JWT completa
- RBAC (3 perfis)
- Age Gate
- Estrutura de banco completa
- Migrations automáticas
- Seeds de dados iniciais
- Docker com persistência
- Frontend básico funcional

### 🚧 A Implementar
- CRUD de lojas e produtos
- Sistema de carrinho
- Checkout e pagamentos
- Carteira e ledger
- Painel administrativo
- Upload de imagens
- Filtros e busca

---

**Sistema pronto para desenvolvimento!** 🎉
