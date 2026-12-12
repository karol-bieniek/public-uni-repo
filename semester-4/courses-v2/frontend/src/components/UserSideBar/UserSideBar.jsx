import styles from './UserSideBar.module.css'

import { Link } from 'react-router-dom';

import CustomButton from '../CustomButtons/CustomButton';
import { useNavigate } from 'react-router-dom';

export default function UserSideBar({ user, isExpanded, actions }) {

    const navigate = useNavigate();
    console.log(user)

    const calc_next_lvl = (lvl) => {
        return lvl * 100;
    }


    return (
        <aside className={`${styles.sideBar} ${isExpanded ? styles.sideBarActive : ''}`}>
            <h3 className={styles.userName}>{user.username}</h3>
            <p className={styles.email}>{user.email}</p>

            <div className={styles.progressWrapper}>
                <div className={styles.progressLabels}>
                    <p className={styles.levelBadge}>Poziom {user.lvl}: </p>
                    <p>{user.exp}/{calc_next_lvl(user.lvl)} EXP</p>
                </div>

                <progress
                    className={styles.progressBar}
                    value={user.exp}
                    max={calc_next_lvl(user.lvl)}
                />
            </div>

            <div className={styles.actions}>
                {user.role !== 'USER' && (
                    <CustomButton variant="primary" onClick={() => navigate('/admin-page')}>
                        Panel {user.role === 'ADMIN' ? 'admina' : 'edytora'}
                    </CustomButton>
                )}
                <CustomButton variant="primary" onClick={() => navigate('/statistics')}>
                    Statystyki
                </CustomButton>
                <CustomButton variant="primary" onClick={() => navigate('/user-page/forum')}>
                    Przejdź do forum
                </CustomButton>
                <CustomButton variant="primary" onClick={() => navigate('/user-page/chat')}>
                    Czat
                </CustomButton>
                {actions.map((btn, index) => (
                    <CustomButton
                        key={index}
                        variant={btn.variant}
                        onClick={btn.onClick}
                    >
                        {btn.label}
                    </CustomButton>
                ))}
            </div>
            
        </aside>
    )
}