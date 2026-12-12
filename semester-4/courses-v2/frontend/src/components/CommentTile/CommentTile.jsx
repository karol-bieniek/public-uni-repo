import styles from './CommentTile.module.css'

import { CustomButton } from '../'
import { getUsernameById, deleteComment, getUserById } from '../../services';

import { useEffect, useState } from 'react';

export default function CommentTile({ comment, currentUserId }) {

    const [username, setUsername] = useState('');
    const [accountRole, setAccountRole] = useState(null);
    
    // Fetch username
    useEffect(() => {
        const fetchUsername = async () => {
            try {
                const name = await getUsernameById(comment.account_id);
                setUsername(name);
            } catch (error) {
                console.error("Błąd podczas pobierania nazwy użytkownika:", error);
            }
        };

        fetchUsername();
    }, [comment.account_id]);

    // Fetch current users' role
    useEffect(() => {
        const fetchUserRole = async () => {
            try {
                const user = await getUserById(currentUserId);
                setAccountRole(user?.role || null);
            } catch (error) {
                console.error("Błąd podczas pobierania roli użytkownika:", error);
            }
        };

        fetchUserRole();
    }, [currentUserId]);

    return (
        <>
            <div className={styles.commentTile}>
                <div className={styles.commentHeader}>
                    <h3>{username}</h3>
                    <div className={styles.commentFooter}>
                        <span className={styles.datetime}> {comment.date} </span>
                        { (comment.account_id == currentUserId || accountRole === 'ADMIN')&& 
                            <CustomButton variant='cancel' onClick={() => {
                                deleteComment(comment.comment_id).then(() => {
                                return window.location.reload()});
                                }}>Usuń komentarz</CustomButton>}
                    </div>
                </div>

                <p className={styles.commentDesc}>{comment.text}</p>
            </div>
        </>


    )
}