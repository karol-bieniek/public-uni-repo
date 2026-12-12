import { useNavigate } from 'react-router-dom';

export default function Login() {

    const navigate = useNavigate();

    const handleLogin = () => {
        console.log("Wysyłam zapytanie do serwera...");
        console.log("Sprawdzam login i hasło...");
        console.log("Zapisuję w pamięci, że użytkownik jest zalogowany...");

        navigate('/user-page');
    };
    return (
        <>
            <h1>Login Page</h1>
            <button onClick={handleLogin}>
                Zaloguj
            </button>
        </>

    )
}