import { useParams } from 'react-router-dom';
import { useState, useEffect } from 'react';

import { LessonsList, Lesson, CustomButton } from '../../components';
import { getLessonsInCourse, getLessonName } from '../../services';
import { useNavigate, useLocation } from 'react-router-dom';

import styles from './Course.module.css'

export default function Course() {
    const navigate = useNavigate();
    const location = useLocation();

    const { studentCourseId } = useParams(); // 'id' musi pasować do nazwy po dwukropku w Route
    const {courseId} = location.state || {};

    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const [lessons, setLessons] = useState(null);



    const [currentLessonId, setCurrentLessonId] = useState(null);
    const [currentLessonName, setCurrentLessonName] = useState(null);



    // Fetch lessons in course
    useEffect(() => {
        setLoading(true);
        getLessonsInCourse(studentCourseId)
            .then(data => {
                setLessons(data)
                setCurrentLessonId(data[0].id)
            })
            .catch(() => setError("Nie udało się pobrać lekcji dla tego kursu."))
            .finally(() => setLoading(false));
    }, [studentCourseId]);

    // console.log("LEKCJE", lessons);


    const handleToggleLesson = (lessonId, isChecked) => {
        setLessons(prevLessons =>
            prevLessons.map(lesson =>
                lesson.id === lessonId ? { ...lesson, is_done: isChecked } : lesson
            )
        );
    }



    if (loading) return <p>Ładowanie danych...</p>;
    if (error) return <p>{error}</p>;
    if (!currentLessonId) return <p>Nie znaleziono lekcji.</p>;

    const currentLesson = lessons?.find((lesson) => lesson.id === currentLessonId);

    return (
        <div className={styles.container}>
            <aside className={styles.lessonsSidebar}>
                <LessonsList lessons={lessons}
                    studentCourseId={studentCourseId}
                    onLessonClick={(lesson) => { setCurrentLessonId(lesson.id) }}
                    onToggleLesson={handleToggleLesson}
                />
            </aside>

            <div className={styles.content}>
                {currentLessonId
                    ? <Lesson lessonId={currentLessonId} studentLessonId={currentLesson?.student_lesson_id} />
                    : <p>Wybierz lekcję z listy</p>
                }
                <CustomButton
                    variant="primary"
                    onClick={() => navigate(`/user-page/course/${courseId}/${currentLessonId}/comments`, { state: { isLesson: true } })}
                >
                    Komentarze lekcji
                </CustomButton>
            </div>
        </div>
    )
}