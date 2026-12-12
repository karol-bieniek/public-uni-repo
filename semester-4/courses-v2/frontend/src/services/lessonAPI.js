import axios from 'axios';
import { API_BASE_URL } from '../config.js';

const BASE_LESSON_API = `${API_BASE_URL}/lesson`;

export const getLessonDetails = async (lessonId) => {
    try {
        const response = await axios.get(`${BASE_LESSON_API}/details/${lessonId}`);
        return response.data;

    } catch (error) {
        console.error("Błąd podczas pobierania komponentów lekcji:", error);
        throw error;
    }
};


export const getLessonsInCourse = async (studentCourseId) => {
    try {
        const response = await axios.get(`${BASE_LESSON_API}/course/${studentCourseId}`);
        return response.data;

    } catch (error) {
        console.error("Błąd podczas pobierania lekcji dla kursu::", error);
        throw error;
    }
};


export const getLessonName = async (lessonId) => {
    try {
        const response = await axios.get(`${BASE_LESSON_API}/name/${lessonId}`);
        return response.data;
    } catch (error) {
        console.error("Błąd podczas pobierania nazwy lekcji:", error);
        throw error;
    }
};

export const toggleLesson = async (lessonId, studentCourseId, isChecked) => {
    try {
        await axios.patch(`${BASE_LESSON_API}/toggle/${lessonId}`,{
            isDone: isChecked,
            studentCourseId: studentCourseId
        });
    } catch (error) {
        console.error("Nie udało się zaktualizować statusu lekcji", error);
        throw error;
    }
};