import styles from './LessonsList.module.css'

import { useState } from 'react'
import { toggleLesson } from '../../services';

export default function LessonsList({ lessons, studentCourseId, onLessonClick, onToggleLesson }) {

    const handleCheckboxChange = async (e, lessonId) => {
        const isChecked = e.target.checked;

        onToggleLesson(lessonId, isChecked);

        try {
            await toggleLesson(lessonId, studentCourseId, isChecked);
        } catch (error) {
            onToggleLesson(lessonId, studentCourseId, !isChecked);
        }
    };

    return (
        <div className={styles.wrapper}>
            <h3 className={styles.header}> LEKCJE </h3>
            {lessons.map((lesson, index) => {
                const isPreviousDone = index === 0 || lessons[index - 1]?.is_done;
                const isLocked = !isPreviousDone && !lesson.is_done;

                return (
                    <div
                        key={lesson.id}
                        className={`${styles.lessonsPlaceHolder} ${isLocked ? styles.locked : ''}`}
                        onClick={() => !isLocked && onLessonClick(lesson)}
                    >
                        <span className={styles.lessonName}>{lesson.name}</span>
                        <div onClick={(e) => e.stopPropagation()}>
                            <input
                                type="checkbox"
                                className={styles.lessonCheck}
                                checked={lesson.is_done || false}
                                disabled={isLocked}
                                onChange={(e) => handleCheckboxChange(e, lesson.id)}
                            />
                        </div>
                    </div>
                );
            })}
        </div>
    );
}