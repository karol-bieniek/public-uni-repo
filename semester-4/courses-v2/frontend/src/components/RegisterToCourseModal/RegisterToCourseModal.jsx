import { CourseFilters, CourseTile } from ".."
import { getAvaliableCoursesToRegister, getAllSubjects, enrollStudentToCourse } from '../../services'
import { useState, useEffect } from "react";


import styles from './RegisterToCourseModal.module.css'

export default function RegisterToCourseModal({ studentId, onEnrolled }) {

    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);


    const [avaliableCourses, setAvaliableCourses] = useState([]);
    const [subjects, setSubjects] = useState([]);

    const [displayedCourses, setDisplayedCourses] = useState([]);


    const handleEnrollToCourse = (course) => {
        enrollStudentToCourse(studentId, course.id)
            .then(() => {
                setDisplayedCourses(prev => prev.filter(c => c.id !== course.id))
                onEnrolled(course)
            })
            .catch(() => console.error("Nie udało się zapisać na kurs."))
    }


    useEffect(() => {
        setLoading(true);
        getAvaliableCoursesToRegister(studentId)
            .then(data => {
                setAvaliableCourses(data);
                setDisplayedCourses(data);
            })
            .catch(() => setError("Nie udało się pobrać dostępnych kursów."))
            .finally(() => setLoading(false));
    }, [studentId]);


    useEffect(() => {
        setLoading(true);
        getAllSubjects()
            .then(data => setSubjects(data))
            .catch(() => setError("Nie udało się pobrać tematów."))
            .finally(() => setLoading(false));
    }, [studentId]);

    if (loading) return <p>Ładowanie danych...</p>;
    if (error) return <p>{error}</p>;
    return (
        <div className={styles.modal} onClick={e => e.stopPropagation()}>

            <div className={styles.modalHeader}>
                <h2>Dostępne kursy</h2>
            </div>

            <div className={styles.modalBody}>
                <CourseFilters courses={avaliableCourses} allSubjects={subjects} onFilterResults={setDisplayedCourses} />

                <div className={styles.avaliableCourses}>
                    {displayedCourses.map(course => (
                        <div className={styles.courseTileWrapper} key={course.id}>
                            <CourseTile course={course}
                                studentId={studentId}
                                buttonDesc="Zapisz się"
                                buttonAction={() => handleEnrollToCourse(course)} />
                        </div>
                    ))}
                    {displayedCourses.length === 0 && (
                        <p className={styles.empty}>Brak kursów spełniających kryteria.</p>
                    )}
                </div>

            </div>
        </div>
    )
}