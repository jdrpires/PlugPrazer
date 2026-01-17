import { Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

const Header = () => {
  const { user, logout } = useAuth();

  return (
    <header>
      <div className="container">
        <Link to="/" style={{ textDecoration: 'none' }}>
          <h1>🔌 PlugPrazer</h1>
        </Link>
        <nav>
          <Link to="/">Home</Link>
          {!user && (
            <>
              <Link to="/login">Login</Link>
              <Link to="/register">Cadastro</Link>
            </>
          )}
          {user && (
            <>
              {user.role === 'ADMIN' && <Link to="/admin">Admin</Link>}
              {user.role === 'SELLER' && <Link to="/seller">Painel Vendedor</Link>}
              {user.role === 'CUSTOMER' && <Link to="/orders">Meus Pedidos</Link>}
              <Link to="/cart">Carrinho</Link>
              <span style={{ color: '#e91e63' }}>{user.name}</span>
              <button className="btn btn-secondary" onClick={logout} style={{ marginLeft: '10px' }}>
                Sair
              </button>
            </>
          )}
        </nav>
      </div>
    </header>
  );
};

export default Header;
