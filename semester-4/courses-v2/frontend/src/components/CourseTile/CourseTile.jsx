import styles from './CourseTile.module.css'
import { useNavigate } from 'react-router-dom';
import { useState } from 'react';

import { CustomButton } from '../'
import { getCourseRating, isUserEnrolledInCourse, submitCourseRating, getUsersCourseRating } from '../../services';
import { use, useEffect } from 'react';

export default function CourseTile({ course, buttonDesc, buttonAction, studentId }) {
    const navigate = useNavigate();

    const [courseRating, setCourseRating] = useState(null);
    const [isUserEnrolled, setIsUserEnrolled] = useState(false);

    //const CURRENT_USER_ID = 1; // HARDCODED UNTIL LOGIN WORKS

    const [userCourseRating, setUserCourseRating] = useState(null);

    useEffect(() => {
        getCourseRating(course.id)
            .then(data => {
                setCourseRating(data.rating);
            })
            .catch(error => {
                console.error("Błąd przy pobieraniu średniej oceny:", error);
                setCourseRating(null);
            });
    }, [course.id]);

    useEffect(() => {
        isUserEnrolledInCourse(studentId, course.id)
            .then(data => {
                setIsUserEnrolled(data.is_enrolled);
            })
            .catch(error => {
                console.error("Błąd przy sprawdzaniu zapisu:", error);
                setIsUserEnrolled(false);
            });
    }, [course.id]);

    useEffect(() => {
        getUsersCourseRating(studentId, course.id)
            .then(data => {
                setUserCourseRating(data.rating);
            })
            .catch(error => {
                console.error("Błąd przy pobieraniu oceny użytkownika:", error);
                setUserCourseRating(null);
            });
    }, [course.id]);

    const handleRateCourse = async (rating) => {
        try {
            // 1. Wyślij rating
            await submitCourseRating(course.id, studentId, rating);
            
            // 2. Pobierz nową średnią z bazy
            const newAvgRating = await getCourseRating(course.id);
            setCourseRating(newAvgRating.rating);
            
            // 3. Pobierz rating użytkownika z bazy (aby upewnić się że się zapisał)
            const userRating = await getUsersCourseRating(studentId, course.id);
            setUserCourseRating(userRating.rating);
            
        } catch (error) {
            console.error("Błąd podczas przesyłania oceny:", error);
        }
    };


    return (
        <>
            <div className={styles.courseHeader}>
                <h3>{course.name}</h3>
                <span className={styles.difficulty}> {course.difficulty} </span>
            </div>

            <p className={styles.courseDesc}>{course.description}</p>

            <div className={styles.courseFooter}>
                {courseRating !== null && <div className={styles.ratingContainer}>
                        <span className={styles.ratingStar}>★ </span>
                        <span className={styles.rating}>{Math.round(courseRating * 10) / 10}</span>
                    </div>}
                {courseRating == null && <span className={styles.rating}>Brak ocen</span>}
                {isUserEnrolled && <span className={styles.submitRating}>
                    {"Oceń kurs:"}
                    <ul>
                        {[1, 2, 3, 4, 5].map((star) => (
                            userCourseRating >= star ? (
                                <li key={star} onClick={() => handleRateCourse(star)} className={styles.ratingStar}>★</li>
                            ) : (
                                <li key={star} onClick={() => handleRateCourse(star)} className={styles.ratingStar}>☆</li>
                            )
                        ))}
                    </ul>
                </span>}
                <div className={styles.buttons}>
                    {isUserEnrolled && (
                        <CustomButton
                            variant='primary'
                            onClick={() => navigate(`/user-page/course/${course.id}/comments`, { state: { isLesson: false } })}
                        >
                            Komentarze
                        </CustomButton>
                    )}
                    <CustomButton
                        variant='primary'
                        onClick={() => buttonAction(course)}
                    >
                        {buttonDesc}
                    </CustomButton>
                    
                </div>
            </div>
        </>


    )
}