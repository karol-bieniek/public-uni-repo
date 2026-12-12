import { useEffect, useMemo, useState } from 'react';
import { useLocation, useNavigate, useParams } from 'react-router-dom';

import { getCommentsByLessonOrCourseId, getUserById, getCourseName, getLessonName, addCommentToLessonOrCourse } from '../../services';
import { CustomButton } from '../../components';

import UserSideBar from '../../components/UserSideBar/UserSideBar';
import UserEditModal from '../../components/UserEditModal/UserEditModal';
import { FaUserCircle } from 'react-icons/fa';

import { CommentTile } from '../../components';

import styles from './Comment.module.css'
import sidebarStyles from '../UserPage/User.module.css';

export default function Comment() {
    const navigate = useNavigate();
    const location = useLocation();
    const { id, courseId, lessonId } = useParams();

    const lessonOrCourseId = lessonId ?? id ?? courseId;
    const isLesson = location.state?.isLesson ?? Boolean(lessonId);

    const [comments, setComments] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const [newCommentText, setNewCommentText] = useState('');

    const [user, setUser] = useState(null);
    const [isSideBar, setIsSideBar] = useState(false);
    const [isEditModalOpen, setIsEditModalOpen] = useState(false);
    const [entityName, setEntityName] = useState('');

    const title = useMemo(() => (isLesson ? `Komentarze lekcji "${entityName}"` : `Komentarze kursu "${entityName}"`), [isLesson, entityName]);
    
    const loggedUser = JSON.parse(
        localStorage.getItem("user")
    );

    const accountId = loggedUser?.id;

    useEffect(() => {
        getUserById(accountId)
            .then(data => setUser(data))
            .catch(() => {})
    }, []);

    const handleLogout = () => navigate('/');
    const handleEdit = () => setIsEditModalOpen(true);
    const handleAchievements = () => {
        navigate('/achievements');
    };
    const sidebarActions = [
        { label: 'Edytuj profil', onClick: handleEdit, variant: 'primary' },
        { label: 'Osiągnięcia', onClick: handleAchievements, variant: 'primary' },
        { label: 'Wyloguj się', onClick: handleLogout, variant: 'cancel' }
    ];

    // fetch course or lesson name
    useEffect(() => {
        if (!lessonOrCourseId) {
            setEntityName('');
            return;
        }

        if (!isLesson) {
            getCourseName(lessonOrCourseId)
                .then(data => setEntityName(data?.name || ''))
                .catch(() => setEntityName(''));
        } else {
            getLessonName(lessonOrCourseId)
                .then(data => setEntityName(data?.name || ''))
                .catch(() => setEntityName(''));
        }
    }, [lessonOrCourseId, isLesson]);

    useEffect(() => {
        if (!lessonOrCourseId) {
            setError('Brak identyfikatora kursu lub lekcji.');
            setLoading(false);
            return;
        }

        setLoading(true);
        getCommentsByLessonOrCourseId(lessonOrCourseId, isLesson)
            .then(data => setComments(Array.isArray(data) ? data : []))
            .catch(() => setError('Nie udało się pobrać komentarzy.'))
            .finally(() => setLoading(false));
    }, [lessonOrCourseId, isLesson]);

    const handleAddComment = async (text) => {
        if (!text) {
            return;
        }

        try {
            await addCommentToLessonOrCourse(lessonOrCourseId, isLesson, accountId, text);
            setNewCommentText('');

            // Odśwież listę komentarzy po zakończeniu zapisu.
            const data = await getCommentsByLessonOrCourseId(lessonOrCourseId, isLesson);
            setComments(Array.isArray(data) ? data : []);
        } catch {
            setError('Nie udało się dodać lub odświeżyć komentarza.');
        }
    };

    const handleCommentSubmit = () => {
        const text = newCommentText.trim();
        handleAddComment(text);
    };

    const handleCommentInputKeyDown = (e) => {
        if (e.key === 'Enter') {
            e.preventDefault();
            handleCommentSubmit();
        }
    };


    if (loading) return <p>Ładowanie komentarzy...</p>;
    if (error) return <p>{error}</p>;

    return (
        <>
            <div className={sidebarStyles.navigationBar}>
                <FaUserCircle
                    className={sidebarStyles.profileIcon}
                    onClick={() => setIsSideBar(true)} />
            </div>

            <UserSideBar user={user || { username: '', email: '', lvl: 1, exp: 0 }} isExpanded={isSideBar} actions={sidebarActions} />

            <div className={styles.commentList}>
                <div className={styles.commentHeader}>
                    <CustomButton 
                        variant
                        ="special"
                        onClick={() => navigate(-1)}>Wróć</CustomButton>
                    <h2 className={styles.sectionTitle}>{title}</h2>
                </div>

                <div className={styles.commentsContainer}>
                    {comments.length === 0 ? (
                        <p>Brak komentarzy.</p>
                    ) : (
                        <ul>
                            {comments.map(comment => (
                                <li key={comment.comment_id} className={styles.commentListItem}>
                                    <CommentTile comment={comment} currentUserId={accountId} />
                                </li>
                            ))}
                        </ul>
                    )}
                </div>
                
                <div className={styles.addCommentSection}>
                    <input
                        type="text"
                        placeholder="Napisz komentarz..."
                        className={styles.commentInput}
                        value={newCommentText}
                        onChange={(e) => setNewCommentText(e.target.value)}
                        onKeyDown={handleCommentInputKeyDown}
                    />
                    <CustomButton variant="primary"
                        className={styles.addCommentButton}
                        onClick={handleCommentSubmit}>
                        Dodaj komentarz
                    </CustomButton>
                </div>
            </div>

            {isSideBar && (
                <div className={sidebarStyles.overLay} onClick={() => setIsSideBar(false)} />
            )}

            {isEditModalOpen && (
                <div
                    className={sidebarStyles.overLay}
                    onClick={(e) => {
                        if (e.target === e.currentTarget) setIsEditModalOpen(false);
                    }}
                >
                    <UserEditModal cancelModal={() => setIsEditModalOpen(false)} />
                </div>
            )}
        </>
    );
}
