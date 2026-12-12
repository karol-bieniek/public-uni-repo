import { getQuizDetails, submitQuizResult, getQuizCompletionStatus, add_exp } from "../../services"

import { useCallback, useEffect, useState } from "react"

import { QuizQuestionComponent, CustomButton } from '../../components';

import styles from './QuizComponent.module.css'

export default function QuizComponent({ quizId, studentLessonId }) {

    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const [quizData, setQuizData] = useState(null);
    const [submitLoading, setSubmitLoading] = useState(false);
    const [submitMessage, setSubmitMessage] = useState(null);
    const [questionStates, setQuestionStates] = useState({});
    const [savedResult, setSavedResult] = useState(null);
    const [isRetaking, setIsRetaking] = useState(false);

    useEffect(() => {
        if (!quizId) return;
        setLoading(true);
        setError(null);
        setQuestionStates({});
        setSubmitMessage(null);
        getQuizDetails(quizId)
            .then(data => {
                setQuizData(data);
                setLoading(false);
                // after loading quiz details, check if user already completed this quiz
                try {
                    const user = JSON.parse(localStorage.getItem("user"));
                    const userId = user?.id;
                    if (userId) {
                        getQuizCompletionStatus(userId, quizId)
                            .then(res => {
                                // res is expected to be an object {answers_correct, answers_incorrect} or null
                                if (res) {
                                    setSavedResult(res);
                                } else {
                                    setSavedResult(null);
                                }
                            })
                            .catch(() => setSavedResult(null));
                    }
                } catch (e) {
                    setSavedResult(null);
                }
            })
            .catch(err => {
                setError("Nie można pobrać danych quizu.");
                setLoading(false);
            });
    }, [quizId]);

    const handleQuestionChange = useCallback((questionId, questionState) => {
        setQuestionStates((prev) => ({
            ...prev,
            [questionId]: questionState
        }));
    }, []);

    const normalizeText = (value) => (value || "").trim().toLowerCase();

    const areSetsEqual = (a, b) => {
        if (a.length !== b.length) return false;
        const bSet = new Set(b);
        return a.every((item) => bSet.has(item));
    };

    const isQuestionCorrect = (questionState) => {
        if (!questionState) return false;

        const { type, answers, selectedAnswers, textAnswer } = questionState;

        if (type === "TEXT") {
            const userAnswer = normalizeText(textAnswer);
            if (!userAnswer) return false;

            const validAnswers = (answers || [])
                .map((ans) => normalizeText(ans.answer))
                .filter(Boolean);

            return validAnswers.includes(userAnswer);
        }

        const correctIds = (answers || [])
            .filter((ans) => ans.is_correct)
            .map((ans) => ans.id);
        const selectedIds = Array.from(new Set(selectedAnswers || []));

        if (type === "SINGLE") {
            return selectedIds.length === 1 && areSetsEqual(selectedIds, correctIds);
        }

        if (type === "MULTY") {
            return areSetsEqual(selectedIds, correctIds);
        }
``
        return false;
    };

    const handleQuizSubmit = async () => {
        if (!quizData?.questions?.length) {
            setSubmitMessage("Brak pytań do sprawdzenia.");
            return;
        }

        if (!studentLessonId) {
            setSubmitMessage("Brak student_lesson_id. Nie można zapisać wyniku.");
            return;
        }

        const questionIds = quizData.questions.map((question) => question.id);
        const loadedQuestions = questionIds.filter((id) => Boolean(questionStates[id]));

        if (loadedQuestions.length !== questionIds.length) {
            setSubmitMessage("Poczekaj na pełne załadowanie wszystkich pytań.");
            return;
        }

        setSubmitLoading(true);
        setSubmitMessage(null);

        try {
            const answersCorrect = questionIds.reduce((acc, questionId) => {
                return acc + (isQuestionCorrect(questionStates[questionId]) ? 1 : 0);
            }, 0);

            const answersIncorrect = questionIds.length - answersCorrect;

            await submitQuizResult({
                answers_correct: answersCorrect,
                answers_incorrect: answersIncorrect,
                quiz_id: quizId,
                student_lesson_id: studentLessonId
            });

            if (answersCorrect > answersIncorrect) {
                await add_exp(accountId, quizData.exp || 0);
            }

            setSavedResult({ answers_correct: answersCorrect, answers_incorrect: answersIncorrect });
            setIsRetaking(false);
            setSubmitMessage(`Wynik zapisany. Poprawne: ${answersCorrect}, niepoprawne: ${answersIncorrect}.`);
        } catch (submitError) {
            setSubmitMessage("Nie udało się zapisać wyniku quizu.");
        } finally {
            setSubmitLoading(false);
        }
    };

    const loggedUser = JSON.parse(
        localStorage.getItem("user")
    );

    const accountId = loggedUser?.id;
   
    if (loading) return <p>Ładowanie danych...</p>;
    if (error) return <p>{error}</p>;

    return (
        <div className={styles.quizContainer}>
            <h2>{quizData.title}</h2>
            <p>{quizData.description}</p>

            {savedResult && !isRetaking ? (
                <div className={styles.savedResult}>
                    <p>Wynik quizu:</p>
                    <div className={styles.resultDetails}>
                        {savedResult.answers_correct}/{savedResult.answers_incorrect+savedResult.answers_correct}
                    </div>
                    <CustomButton
                        variant="primary"
                        onClick={() => {
                            setIsRetaking(true);
                            setQuestionStates({});
                            setSubmitMessage(null);
                        }}
                    >
                        Powtórz quiz
                    </CustomButton>
                </div>
            ) : (
                <>
                    {quizData.questions.map((qId, index) => (
                        <div key={index} className={styles.questionContainer}>
                            <QuizQuestionComponent quizQuestionId={qId.id} onQuestionChange={handleQuestionChange} />
                        </div>
                    ))}
                    <CustomButton variant="primary" onClick={handleQuizSubmit} disabled={submitLoading}>
                        Prześlij odpowiedzi
                    </CustomButton>
                    {submitMessage && <p>{submitMessage}</p>}
                </>
            )}
        </div>
    )
}