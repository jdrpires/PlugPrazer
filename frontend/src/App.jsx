import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { AuthProvider } from './context/AuthContext';
import { useState } from 'react';
import AgeGate from './components/AgeGate';
import Header from './components/Header';
import Home from './pages/Home';
import Login from './pages/Login';
import Register from './pages/Register';

function App() {
  const [ageAccepted, setAgeAccepted] = useState(false);

  return (
    <AuthProvider>
      <BrowserRouter>
        {!ageAccepted && <AgeGate onAccept={() => setAgeAccepted(true)} />}
        {ageAccepted && (
          <>
            <Header />
            <Routes>
              <Route path="/" element={<Home />} />
              <Route path="/login" element={<Login />} />
              <Route path="/register" element={<Register />} />
            </Routes>
          </>
        )}
      </BrowserRouter>
    </AuthProvider>
  );
}

export default App;
