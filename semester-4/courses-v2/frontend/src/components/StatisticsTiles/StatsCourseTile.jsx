import styles from './StatisticsTiles.module.css'

import { getCourseCompletionStatus } from '../../services';

import { useEffect, useState } from 'react';

export default function StatsCourseTile({ course, currentUserId }) {

    const [completionStatus, setCompletionStatus] = useState(null);
    const [percentage, setPercentage] = useState(0);

    useEffect(() => {
        const fetchCompletionStatus = async () => {
            try {
                const status = await getCourseCompletionStatus(currentUserId, course.id);
                setCompletionStatus(status);
                if (status.total_lessons > 0) {
                    const calculatedPercentage = 
                        Math.round((status.lessons_completed / status.total_lessons) * 1000) / 10;
                    setPercentage(calculatedPercentage);
                } else {
                    setPercentage(0);
                }
            } catch (error) {
                console.error('Error fetching course completion status:', error);
            }
        };

        fetchCompletionStatus();
    }, [currentUserId, course.id]);

    return (
        <>
            <div className={styles.statsTile}>
                <div className={styles.largeText}>{course.name}</div>
                <div className={styles.bigCounter}>{percentage}%</div>
            </div>
        </>
    )
}

