import { useState } from 'react';
import { useNavigate } from 'react-router-dom';

import { CustomButton } from '../../components';
import { API_BASE_URL } from '../../config.js';

import './Login.css';

export default function Login() {
    const navigate = useNavigate();

    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');

    const handleSignIn = async (e) => {
    e.preventDefault();

    try {

        const response = await fetch(
            `${API_BASE_URL}/accounts/login`,
            {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    email,
                    password
                }),
            }
        );

        const data = await response.json();

        if (response.ok) {
            console.log('Zalogowano', data);


        localStorage.setItem("user", JSON.stringify(data.user));

        navigate('/user-page');
        } else {

            alert(data.error);
        }

    } catch (error) {

        console.error(error);

        alert('Błąd połączenia z backendem');
    }
};

    return (
        <div className="login-container">
            <div className="login-box">

                <h2>Logowanie</h2>

                <form onSubmit={handleSignIn}>

                    <div className="form-group">
                        <label>Email</label>

                        <input
                            type="email"
                            placeholder="Wpisz email"
                            value={email}
                            onChange={(e) => setEmail(e.target.value)}
                            required
                        />
                    </div>

                    <div className="form-group">
                        <label>Hasło</label>

                        <input
                            type="password"
                            placeholder="Wpisz hasło"
                            value={password}
                            onChange={(e) => setPassword(e.target.value)}
                            required
                        />
                    </div>

                    <CustomButton
                        variant="primary"
                        className="login-btn"
                    >
                        Zaloguj się
                    </CustomButton>

                </form>
            </div>
        </div>
    );
}