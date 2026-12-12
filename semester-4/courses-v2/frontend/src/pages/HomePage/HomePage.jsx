import { useNavigate } from 'react-router-dom';
import './HomePage.css';

export default function HomePage() {

    const navigate = useNavigate();

    const handleLogin = () => {
        navigate('/login');
    };

    const handleRegister = () => {
        navigate('/register');
    };

    return (
        <div className="home-container">

            <div className="home-card">

                <h1 className="title">Witamy </h1>
                <p className="subtitle">
                    Zaloguj się lub załóż konto, aby rozpocząć
                </p>

                <div className="buttons">
                    <button className="btn login" onClick={handleLogin}>
                        Zaloguj
                    </button>

                    <button className="btn register" onClick={handleRegister}>
                        Zarejestruj się
                    </button>
                </div>

            </div>

        </div>
    );
}