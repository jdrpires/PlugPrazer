import { useState, useEffect } from 'react';

const AgeGate = ({ onAccept }) => {
  const [accepted, setAccepted] = useState(false);

  useEffect(() => {
    const ageAccepted = localStorage.getItem('age_gate_accepted');
    if (ageAccepted === 'true') {
      setAccepted(true);
      onAccept();
    }
  }, []);

  const handleAccept = () => {
    localStorage.setItem('age_gate_accepted', 'true');
    setAccepted(true);
    onAccept();
  };

  if (accepted) return null;

  return (
    <div className="modal-overlay">
      <div className="modal">
        <h2>⚠️ Aviso de Conteúdo Adulto</h2>
        <p style={{ marginBottom: '20px', lineHeight: '1.6' }}>
          Este site contém produtos destinados exclusivamente para maiores de 18 anos.
        </p>
        <p style={{ marginBottom: '20px', lineHeight: '1.6' }}>
          Ao continuar, você confirma que tem 18 anos ou mais e concorda com nossos 
          <strong> Termos de Uso</strong> e <strong>Política de Privacidade</strong>.
        </p>
        <div className="alert alert-warning">
          <strong>Importante:</strong> Este marketplace vende produtos eróticos. 
          Não comercializamos conteúdo pornográfico.
        </div>
        <div className="modal-actions">
          <button className="btn btn-secondary" onClick={() => window.location.href = 'https://google.com'}>
            Sou menor de 18
          </button>
          <button className="btn btn-primary" onClick={handleAccept}>
            Tenho 18+ e aceito
          </button>
        </div>
      </div>
    </div>
  );
};

export default AgeGate;
