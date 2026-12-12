import axios from 'axios';
import { API_BASE_URL } from '../config.js';

const BASE_SUBJECT_API = `${API_BASE_URL}/quiz`;

export const getQuizzesForUser = async (userId) => {
    try {
        const response = await axios.get(`${BASE_SUBJECT_API}/user/${userId}`);
        return response.data;

    } catch (error) {
        console.error("Błąd podczas pobierania quizów dla użytkownika:", error);
        throw error;
    }
};

export const getQuizDetails = async (quizId) => {
    try {
        const response = await axios.get(`${BASE_SUBJECT_API}/${quizId}`);
        return response.data;

    } catch (error) {
        console.error("Błąd podczas pobierania szczegółów quizu:", error);
        throw error;
    }
};


export const getQuizQuestionDetails = async (quizQuestionId) => {
    try {
        const response = await axios.get(`${BASE_SUBJECT_API}/question/${quizQuestionId}`);
        return response.data;

    } catch (error) {
        console.error("Błąd podczas pobierania szczegółów pytania quizu:", error);
        throw error;
    }
};


export const submitQuizResult = async ({
    answers_correct,
    answers_incorrect,
    quiz_id,
    student_lesson_id
}) => {
    try {
        const response = await axios.post(`${BASE_SUBJECT_API}/submit`, {
            answers_correct,
            answers_incorrect,
            quiz_id,
            student_lesson_id
        });
        return response.data;
    } catch (error) {
        console.error("Błąd podczas zapisywania wyniku quizu:", error);
        throw error;
    }
};