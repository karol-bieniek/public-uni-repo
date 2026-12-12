import { Link, Navigate, useNavigate } from 'react-router-dom';
import { UserSideBar, CourseTile, CustomButton, UserEditModal, RegisterToCourseModal, ApplyRoleModal } from '../../components';
import { useState, useEffect } from 'react';

import { getUserById, getCoursesForStudent, unenrollStudentFromCourse, sendApplication } from '../../services';

import { FaUserCircle } from 'react-icons/fa';
import styles from './User.module.css'



export default function User() {
    const navigate = useNavigate();

    const [isApplyModalOpen, setIsApplyModalOpen] = useState(false);
    const [applicationType, setApplicationType] = useState('EDITOR');

    const [isSideBar, setIsSideBar] = useState(false);
    const [isEditModalOpen, setIsEditModalOpen] = useState(false);
    const [isRegisterModal, setIsRegisterModal] = useState(false);

    const [user, setUser] = useState(null);
    const [allCourses, setAllCourses] = useState([]);

    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    const lastCourse = allCourses[allCourses.length - 1];
    const courses = allCourses.slice(0, -1);

    const handleLogout = () => {
        navigate('/');
    }
    const handleAchievements = () => {
        navigate('/achievements');
    };
    const handleEdit = () => {
        setIsSideBar(false);
        setIsEditModalOpen(true);
    }

    const handleSendApplication = (accountId, selectedRole) => {
        console.log(`ID_USER: ${accountId}; TYPE: ${selectedRole}`);

        sendApplication({
            account_id: accountId,
            type: selectedRole
        })
            .then(() => {
                alert(`Wniosek o status ${selectedRole} został wysłany!`);
                setIsApplyModalOpen(false);
            })
            .catch((err) => {
                alert(err.message || "Błąd podczas wysyłania wniosku.");
            });
    }


    const sidebarActions = [
        { label: 'Edytuj profil', onClick: handleEdit, variant: 'primary' },
        { label: 'Osiągnięcia', onClick: handleAchievements, variant: 'primary' },
        ...(user?.role !== 'ADMIN' ? [{ label: 'Złóż wniosek', onClick: () => setIsApplyModalOpen(true), variant: 'special' }] : []),
        { label: 'Wyloguj się', onClick: handleLogout, variant: 'cancel' }
    ];

    const goToCourse = (course) => {
        navigate(`/user-page/course/${course.student_course_id}`, {
            state: {
                courseId: course.id
            }
        });
    }

    const handleUnenroll = (course) => {
        unenrollStudentFromCourse(accountId, course.id)
            .then(() => {
                setAllCourses(prev => prev.filter(c => c.id !== course.id))
            })
            .catch(() => setError("Nie udało się wypisać z kursu."))
    }



    const loggedUser = JSON.parse(
        localStorage.getItem("user")
    );

    const accountId = loggedUser?.id;

    useEffect(() => {
        setLoading(true);
        getUserById(accountId)
            .then(data => setUser(data))
            .catch(() => setError("Nie udało się pobrać danych użytkownika."))
            .finally(() => setLoading(false));
    }, [accountId]);


    // Fetch courses for student
    useEffect(() => {
        setLoading(true);
        getCoursesForStudent(accountId)
            .then(data => setAllCourses(data))
            .catch(() => setError("Nie udało się pobrać danych kursów."))
            .finally(() => setLoading(false));
    }, [accountId]);


    if (loading) return <p>Ładowanie danych...</p>;
    if (error) return <p>{error}</p>;
    if (!user) return <p>Nie znaleziono użytkownika.</p>;


    return (
        <>
            <div className={styles.navigationBar}>
                <FaUserCircle
                    className={styles.profileIcon}
                    onClick={() => setIsSideBar(true)} />
            </div>


            <UserSideBar user={user} isExpanded={isSideBar} actions={sidebarActions} />


            <div className={styles.pageContainer}>
                <h3 className={styles.sectionTitle} >Moje kursy</h3>
                <CustomButton variant='special'
                    className={styles.enrollButton}
                    onClick={() => setIsRegisterModal(true)}>
                    Zapisz się kurs
                </CustomButton>


                {lastCourse && (
                    <div className={styles.continueCourse}>
                        <h5>Dokończ kurs</h5>
                        <CourseTile course={lastCourse} buttonAction={goToCourse} buttonDesc={'Kontunuuj'} studentId={accountId} />
                        <CustomButton variant='cancel'
                            className={styles.deleteButton}
                            onClick={() => handleUnenroll(lastCourse)}>
                            Wypisz się
                        </CustomButton>
                    </div>
                )}

                <ul className={styles.coursesList}>
                    {courses.map((course) => (
                        <li key={course.id} className={styles.courseCard}>
                            <>
                                <CourseTile course={course} buttonAction={goToCourse} buttonDesc={"Przejdź do"} studentId={accountId} />
                                <CustomButton variant='cancel'
                                    className={styles.deleteButton}
                                    onClick={() => handleUnenroll(course)}>
                                    Wypisz się
                                </CustomButton>
                            </>
                        </li>
                    ))}
                </ul>
            </div>



            {isSideBar && (
                <div className={styles.overLay} onClick={() => setIsSideBar(false)} />
            )}

            {isEditModalOpen && (
                <div
                    className={styles.overLay}
                    onClick={(e) => {
                        if (e.target === e.currentTarget) setIsEditModalOpen(false);
                    }}
                >
                    <UserEditModal
                        cancelModal={() => setIsEditModalOpen(false)}
                        onUserUpdate={setUser}
                    />
                </div>
            )}

            {isRegisterModal && (
                <div className={styles.overLay} onClick={() => setIsRegisterModal(false)}>
                    <RegisterToCourseModal studentId={accountId}
                        onEnrolled={(course) => {
                            setAllCourses(prev => [...prev, course])
                        }}
                    />
                </div>
            )}

            <ApplyRoleModal
                isOpen={isApplyModalOpen}
                onClose={() => setIsApplyModalOpen(false)}
                onSend={handleSendApplication}
                account={user}
            />

        </>




    )
}