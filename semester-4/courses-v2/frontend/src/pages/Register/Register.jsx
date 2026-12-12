import { useState } from 'react';
import { useNavigate } from 'react-router-dom';

import { CustomButton } from '../../components';
import { API_BASE_URL } from '../../config.js';

import './Register.css';

export default function Register() {
    const navigate = useNavigate();

    const [username, setUsername] = useState('');
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const API_BASE = API_BASE_URL;
    const handleSignUp = async (e) => {
    e.preventDefault();

    try {
        const res = await fetch(`${API_BASE}/accounts`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                username,
                email,
                password
            }),
        });

        if (!res.ok) throw new Error("Failed to create account");

        const userData = await res.json();

        console.log("Utworzono konto:", userData);

        navigate('/login');

    } catch (error) {
        console.error("Błąd rejestracji:", error);
    }
};

    return (
        <div className="login-container">
            <div className="login-box">

                <h2>Rejestracja</h2>

                <form onSubmit={handleSignUp}>

                    <div className="form-group">
                        <label>Nazwa użytkownika</label>
                        <input
                            type="text"
                            placeholder="Wybierz nazwę użytkownika"
                            value={username}
                            onChange={(e) => setUsername(e.target.value)}
                            required
                        />
                    </div>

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
                        type="submit"
                        variant="primary"
                        className="login-btn"
                    >
                        Zarejestruj się
                    </CustomButton>

                </form>
            </div>
        </div>
    );
}