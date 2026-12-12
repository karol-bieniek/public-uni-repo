import { useState, useEffect } from 'react';
import { CustomButton } from '../../components';
import styles from './ApplyRoleModal.module.css';

const roleLabels = {
    EDITOR: 'Edytor',
    ADMIN: 'Administrator'
};

export default function ApplyRoleModal({ isOpen, onClose, onSend, account }) {
    const [selectedValue, setSelectedValue] = useState('');

    const role = account?.role?.trim().toUpperCase();

    let availableRoles = [];
    if (role === 'USER') {
        availableRoles = ['EDITOR', 'ADMIN'];
    } else if (role === 'EDITOR') {
        availableRoles = ['ADMIN'];
    }

    useEffect(() => {
        if (isOpen && availableRoles.length > 0) {
            setSelectedValue(availableRoles[0]);
        }
    }, [isOpen, role]);

    if (!isOpen) return null;

    if (role === 'ADMIN' || availableRoles.length === 0) {
        return (
            <div className={styles.overLay} onClick={onClose}>
                <div className={styles.modalContent} onClick={(e) => e.stopPropagation()}>
                    <h3>Złóż wniosek o nową rolę</h3>
                    <p>
                        {role === 'ADMIN'
                            ? 'Posiadasz już najwyższą rolę (Administrator) i nie możesz złożyć kolejnych wniosków.'
                            : 'Nie można ustalić Twojej roli. Odśwież stronę i spróbuj ponownie.'}
                    </p>
                    <CustomButton variant="special" onClick={onClose}>
                        Zamknij
                    </CustomButton>
                </div>
            </div>
        );
    }

    const handleSend = () => {
        onSend(account.id, selectedValue);
        onClose();
    };

    return (
        <div className={styles.overLay} onClick={onClose}>
            <div className={styles.modalContent} onClick={(e) => e.stopPropagation()}>
                <h3>Złóż wniosek o nową rolę</h3>

                <select
                    value={selectedValue}
                    onChange={(e) => setSelectedValue(e.target.value)}
                    className={styles.selectInput}
                    disabled={availableRoles.length === 1}
                >
                    {availableRoles.map((r) => (
                        <option key={r} value={r}>
                            {roleLabels[r]}
                        </option>
                    ))}
                </select>

                <CustomButton variant="special" onClick={handleSend}>
                    Wyślij
                </CustomButton>
            </div>
        </div>
    );
}