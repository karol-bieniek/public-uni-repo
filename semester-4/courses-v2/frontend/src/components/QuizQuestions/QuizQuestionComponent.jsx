import { getQuizQuestionDetails } from "../../services"

import { useEffect, useState } from "react"

import styles from './QuizQuestionComponent.module.css'

export default function QuizQuestionComponent({ quizQuestionId, onQuestionChange }) {

    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const [quizQuestionData, setQuizQuestionData] = useState(null);

    useEffect(() => {
        if (!quizQuestionId) return;
        setLoading(true);
        setError(null);
        setSelectedAnswers([]);
        setNewAnswerText("");
        getQuizQuestionDetails(quizQuestionId)
            .then(data => {
                setQuizQuestionData(data);
                setLoading(false);
            })
            .catch(err => {
                setError("Nie można pobrać danych pytania.");
                setLoading(false);
            });
    }, [quizQuestionId]);

    const [newAnswerText, setNewAnswerText] = useState("");
    const [selectedAnswers, setSelectedAnswers] = useState([]);
    
    const handleAnswerSubmit = () => {};
    
    const handleAnswerInputKeyDown = (e) => {
        if (e.key === 'Enter') {
            handleAnswerSubmit();
        }
    };
    
    const handleCheckboxChange = (answerId) => {
        setSelectedAnswers(prev =>
            prev.includes(answerId)
                ? prev.filter(id => id !== answerId)
                : [...prev, answerId]
        );
    };
    
    const handleRadioChange = (answerId) => {
        setSelectedAnswers([answerId]);
    };

    useEffect(() => {
        if (!quizQuestionData || !onQuestionChange) return;

        onQuestionChange(quizQuestionData.id, {
            questionId: quizQuestionData.id,
            type: quizQuestionData.type,
            answers: quizQuestionData.answers || [],
            selectedAnswers,
            textAnswer: newAnswerText
        });
    }, [quizQuestionData, selectedAnswers, newAnswerText, onQuestionChange]);
   
    if (loading) return <p>Ładowanie danych...</p>;
    if (error) return <p>{error}</p>;

    return (
        <div>
            <h3>{quizQuestionData.question}</h3>
            {quizQuestionData.type == "MULTY" && 
            <div>
                {quizQuestionData.answers.map((ans, index) => (
                    <div key={index} className={styles.answerOption}>
                        <input
                            type="checkbox"
                            id={`answer-${quizQuestionData.id}-${index}`}
                            checked={selectedAnswers.includes(ans.id || index)}
                            onChange={() => handleCheckboxChange(ans.id || index)}
                            className={styles.answerCheckbox}
                        />
                        <label htmlFor={`answer-${quizQuestionData.id}-${index}`}>{ans.answer}</label>
                    </div>
                ))}
            </div>
            }
            {quizQuestionData.type == "TEXT" &&
            <div className={styles.addCommentSection}>
                <input
                    type="text"
                    placeholder="Wpisz odpowiedź..."
                    className={styles.answerInput}
                    onChange={(e) => setNewAnswerText(e.target.value)}
                    onKeyDown={handleAnswerInputKeyDown}
                />
            </div>
            }
            {quizQuestionData.type == "SINGLE" &&
            <div>
                {quizQuestionData.answers.map((ans, index) => (
                    <div key={index} className={styles.answerOption}>
                        <input
                            type="radio"
                            id={`answer-${quizQuestionData.id}-${index}`}
                            name={`singleAnswer-${quizQuestionData.id}`}
                            checked={selectedAnswers.includes(ans.id || index)}
                            onChange={() => handleRadioChange(ans.id || index)}
                            className={styles.answerCheckbox}
                        />
                        <label htmlFor={`answer-${quizQuestionData.id}-${index}`}>{ans.answer}</label>
                    </div>
                ))}
            </div>
            }
        </div>
        
    )
}