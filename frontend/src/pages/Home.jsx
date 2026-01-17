const Home = () => {
  return (
    <div className="container">
      <div className="card">
        <h2>Bem-vindo ao PlugPrazer</h2>
        <p>Marketplace de produtos eróticos - Somente para maiores de 18 anos</p>
        <div className="alert alert-warning" style={{ marginTop: '20px' }}>
          <strong>Sistema em desenvolvimento (MVP)</strong>
          <br />
          Este é um protótipo funcional. Funcionalidades completas em breve.
        </div>
      </div>

      <div className="card">
        <h3>Contas de Teste</h3>
        <ul style={{ lineHeight: '2' }}>
          <li><strong>Admin:</strong> admin@plugprazer.com / admin123</li>
          <li><strong>Vendedor:</strong> vendedor@test.com / vendedor123</li>
          <li><strong>Cliente:</strong> cliente@test.com / cliente123</li>
        </ul>
      </div>

      <div className="card">
        <h3>Funcionalidades Implementadas</h3>
        <ul style={{ lineHeight: '2' }}>
          <li>✅ Sistema de autenticação (JWT)</li>
          <li>✅ RBAC (Admin, Vendedor, Cliente)</li>
          <li>✅ Age Gate (confirmação 18+)</li>
          <li>✅ Estrutura de banco de dados completa</li>
          <li>✅ Migrations e Seeds</li>
          <li>✅ Docker com persistência</li>
        </ul>
      </div>
    </div>
  );
};

export default Home;
