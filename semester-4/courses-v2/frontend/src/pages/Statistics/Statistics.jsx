import { useEffect, useMemo, useState } from 'react';
import { useLocation, useNavigate, useParams } from 'react-router-dom';

import { CustomButton } from '../../components';

import UserSideBar from '../../components/UserSideBar/UserSideBar';
import UserEditModal from '../../components/UserEditModal/UserEditModal';
import { FaUserCircle } from 'react-icons/fa';

import StatsCourseTile from '../../components/StatisticsTiles/StatsCourseTile';
import StatsQuizTile from '../../components/StatisticsTiles/StatsQuizTile';

import { getUserById, getCoursesForStudent, getQuizzesForUser, getCompletedLessons } from '../../services';

import styles from './Statistics.module.css'
import sidebarStyles from '../UserPage/User.module.css';

export default function Statistics() {
    const navigate = useNavigate();
    const location = useLocation();
    const { id, courseId, lessonId } = useParams();

    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    const [user, setUser] = useState(null);
    const [isSideBar, setIsSideBar] = useState(false);
    const [isEditModalOpen, setIsEditModalOpen] = useState(false);

    const [quizzes, setQuizzes] = useState([]);
    const [courses, setCourses] = useState([]);

    const [completedLessons, setCompletedLessons] = useState(0);


    const loggedUser = JSON.parse(
        localStorage.getItem("user")
    );

    const accountId = loggedUser?.id;

    useEffect(() => {
        getUserById(accountId)
            .then(data => setUser(data))
            .catch(() => {}).finally(() => setLoading(false))
    }, []);

    useEffect(() => {
        getQuizzesForUser(accountId)
            .then(data => setQuizzes(data))
            .catch(() => {}).finally(() => setLoading(false))
    }, []);

    useEffect(() => {
        getCoursesForStudent(accountId)
            .then(data => setCourses(data))
            .catch(() => {}).finally(() => setLoading(false))
    }, []);

    useEffect(() => {
        getCompletedLessons(accountId)
            .then(data => setCompletedLessons(data))
            .catch(() => {}).finally(() => setLoading(false))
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

    if (loading) return <p>Ładowanie statystyk...</p>;
    if (error) return <p>{error}</p>;

    return (
        <>
            <div className={sidebarStyles.navigationBar}>
                <FaUserCircle
                    className={sidebarStyles.profileIcon}
                    onClick={() => setIsSideBar(true)} />
            </div>

            <UserSideBar user={user || { username: '', email: '', lvl: 1, exp: 0 }} isExpanded={isSideBar} actions={sidebarActions} />

            <div className={styles.content}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
                    <CustomButton 
                        variant="special"
                        onClick={() => navigate(-1)}>Wróć</CustomButton>
                    <h2 className={styles.sectionTitle}>Twoje statystyki</h2>
                </div>
                <div className={styles.statsContainer}>
                    <div className={styles.statsLeftCol}>
                        <div className={styles.statsLessons}>
                            <div className={styles.lessonCount}>
                                <div className={styles.largeText}>Liczba ukończonych lekcji: </div>
                                <div className={styles.bigCounter}>{completedLessons}</div>
                            </div>
                        </div>
                        <div className={styles.statsCoursesContainer}>
                            <div className={styles.largeText}>Procent realizacji kursów:</div>
                            <ul>
                                {courses.map(course => (
                                    <li key={course.id} className={styles.courseListItem}>
                                        <StatsCourseTile course={course} currentUserId={accountId} />
                                    </li>
                                ))}
                            </ul>
                        </div>
                    </div>
                    <div className={styles.statsRightCol}>
                        <div className={styles.statsQuizesContainer}>
                            <div className={styles.largeText}>Wyniki testów:</div>
                            <ul>
                                {quizzes.map(quiz => (
                                    <li key={quiz.quiz_id} className={styles.courseListItem}>
                                        <StatsQuizTile quiz={quiz} currentUserId={accountId} />
                                    </li>
                                ))}
                            </ul>
                        </div>
                    </div>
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
