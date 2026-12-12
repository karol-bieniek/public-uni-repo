import styles from './StatisticsTiles.module.css'

import { getQuizCompletionStatus } from '../../services';

import { useEffect, useState } from 'react';

export default function StatsQuizTile({ quiz, currentUserId }) {

    const [completionStatus, setCompletionStatus] = useState(false);
    const [totalAnswers, setTotalAnswers] = useState(0);

    useEffect(() => {
        const fetchCompletionStatus = async () => {
            try {
                const status = await getQuizCompletionStatus(currentUserId, quiz.quiz_id);
                setCompletionStatus(status);
                setTotalAnswers(status.answers_correct + status.answers_incorrect);
            } catch (error) {
                console.error('Error fetching quiz completion status:', error);
            }
        };

        fetchCompletionStatus();
    }, [currentUserId, quiz.quiz_id]);


    return (
        <>
            <div className={styles.statsTile}>
                <div className={styles.largeText}>{quiz.quiz_title}</div>
                <div className={styles.bigCounter}>{completionStatus?.answers_correct}/{totalAnswers}</div>
            </div>
        </>
    )
}