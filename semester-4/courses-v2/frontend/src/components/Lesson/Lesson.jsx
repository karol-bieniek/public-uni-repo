import { getLessonDetails } from "../../services"

import { useEffect, useState } from "react"

import { QuizComponent, CustomButton } from '../../components';

import ReactMarkdown from 'react-markdown';

import styles from './Lesson.module.css'

export default function Lesson({ lessonId, studentLessonId }) {


    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const [lessonDetails, setLessonDetails] = useState([]);


    useEffect(() => {
        if (!lessonId) return;
        setLoading(true);
        getLessonDetails(lessonId)
            .then(data => setLessonDetails(data))
            .catch(() => setError("Nie udało się pobrać komponentów."))
            .finally(() => setLoading(false));
    }, [lessonId]);





    const renderComponent = (comp) => {
        switch (comp.type) {
            case "TEXT": return (
                <ReactMarkdown key={comp.id}>
                    {comp.text_content}
                </ReactMarkdown>
            );
            case "IMAGE": return <img key={comp.id} src={comp.image_url} className={styles.image} />;
            case "QUIZ": return <QuizComponent key={comp.id} quizId={comp.quiz_id} studentLessonId={studentLessonId} />;
            default: return null;
        }
    };

    if (loading) return <p>Ładowanie danych...</p>;
    if (error) return <p>{error}</p>;

    // console.log('LESSONS DETAILT', lessonDetails);

    return (
        <div className={styles.lessonWraper}>
            {lessonDetails.map(comp =>
                <div key={comp.id}>
                    {renderComponent(comp)}
                    <hr />
                </div>
            )}
        </div>

    )
}