import styles from './UserEditModal.module.css'
import { CustomButton } from '../../components';
import { Navigate } from 'react-router-dom';

import { useState } from 'react';

import { updateUserData } from '../../services'

export default function UserEditModal({ cancelModal, onUserUpdate }) {

    const [isCorrectPasswd, setIsCorrectPasswd] = useState(true);
    const [updateStatus, setUpdateStatus] = useState('');

    const handleEdit = async (formData) => {

        if (formData.get('oldPassword') !== '') {
            setIsCorrectPasswd(formData.get('oldPassword') === USER.password);
        } else {
            setIsCorrectPasswd(true);
        }

        if (!isCorrectPasswd) return;

        const userData = {
            username: formData.get('userName') || null,
            email: formData.get('userEmail') || null,
            password: formData.get('newPassword') || null
        };


        updateUserData(USER.id, userData)
            .then((updatedData) => {
                setUpdateStatus("Pomyślnie zaktualizowano");
                const updatedLocalUser = {
                    ...USER,
                    id: updatedData.id,
                    name: updatedData.name,
                    email: updatedData.email
                };
                onUserUpdate(updatedLocalUser)
                localStorage.setItem('user', JSON.stringify(updatedLocalUser));
            })
            .catch((error) => {
                console.error("Pełny błąd z serwera:", error);
                if (error.response && error.response.data && error.response.data.error) {
                    const serverErrorMessage = error.response.data.error;
                    setUpdateStatus(`Błąd: ${serverErrorMessage}`);
                } else {
                    setUpdateStatus("Błąd połączenia z serwerem. Spróbuj ponownie.");
                }
            });
    }

    const USER = JSON.parse(localStorage.getItem('user'));

    return (
        <div className={styles.window}>
            <h3>Edytuj profil</h3>
            <hr />

            <form action={handleEdit} className={styles.form}>
                <div className={styles.field}>
                    <label htmlFor="userName">Zmień nazwę </label>
                    <input
                        type="text"
                        id="userName"
                        name="userName"
                        placeholder="Nowa nazwa"
                    />
                </div>

                <div className={styles.field}>
                    <label htmlFor="userEmail">Zmień email</label>
                    <input
                        type="email"
                        id="userEmail"
                        name="userEmail"
                        placeholder="nowy@email.com"
                    />
                </div>

                <fieldset className={styles.passwordSection}>
                    <legend>Zmiana hasła</legend>
                    <div className={styles.field}>
                        <label htmlFor="oldPassword">Stare hasło</label>
                        <input
                            type="password"
                            id="oldPassword"
                            name="oldPassword"
                            className={!isCorrectPasswd ? styles.inputError : ''}
                        />
                    </div>
                    {!isCorrectPasswd && (
                        <span className={styles.errorMessage}>
                            Niepoprawne stare hasło. Spróbuj ponownie.
                        </span>
                    )}

                    <div className={styles.field}>
                        <label htmlFor="newPassword">Nowe hasło</label>
                        <input
                            type="password"
                            id="newPassword"
                            name="newPassword"
                        />
                    </div>
                </fieldset>

                {updateStatus && (
                    <div className={`
                            ${styles.updateStatus}
                            ${updateStatus.includes('Pomyślnie') ? styles.statusSuccess : ''}
                            ${updateStatus.includes('Błąd') ? styles.statusError : ''}
                            ${updateStatus.includes('Zapisywanie') ? styles.statusLoading : ''}
                        `}>
                        <p>{updateStatus}</p>
                    </div>
                )}

                <div className={styles.buttons}>
                    <CustomButton type="submit" variant='special'>
                        Zapisz zmiany
                    </CustomButton>

                    <CustomButton variant='cancel' onClick={cancelModal}>
                        Anuluj
                    </CustomButton>
                </div>
            </form>


        </div>
    )
}