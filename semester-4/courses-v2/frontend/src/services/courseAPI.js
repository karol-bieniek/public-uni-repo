
import axios from 'axios';
import { API_BASE_URL } from '../config.js';

const BASE_COURSE_API = `${API_BASE_URL}/courses`;

export const getCoursesForStudent = async (studentId) => {
    try {
        const response = await axios.get(`${BASE_COURSE_API}/student/${studentId}`);
        return response.data; // Axiost automatycznie parsuje na JSON

    } catch (error) {
        // Axios automatycznie "łapie" błędy HTTP (np. 404, 500)
        console.error("Błąd podczas pobierania kursów dla użytkownika:", error);
        throw error;
    }
};


export const getCourseElements = async (courseId) => {
    try {
        const response = await axios.get(`${BASE_COURSE_API}/${courseId}`);
        return response.data;

    } catch (error) {
        console.error("Błąd podczas pobierania kursu:", error);
        throw error;
    }
}



export const getAvaliableCoursesToRegister = async (studentId) => {
    try {
        const response = await axios.get(`${BASE_COURSE_API}/avaliable/${studentId}`);
        return response.data;

    } catch (error) {
        console.error("Błąd podczas pobierania kursów dostępnych do zapisania się dla użytkownika:", error);
        throw error;
    }
};


export const unenrollStudentFromCourse = async (studentId, courseId) => {
    try {
        const response = await axios.patch(`${BASE_COURSE_API}/unenroll/${courseId}/${studentId}`);
        return response.data;

    } catch (error) {
        console.error("Nie udało się wypisać z kursu:", error);
        throw error;
    }
}


export const enrollStudentToCourse = async (studentId, courseId) => {
    try {
        const response = await axios.post(`${BASE_COURSE_API}/enroll/${courseId}/${studentId}`);
        return response.data;

    } catch (error) {
        console.error("Nie udało się zapisać na kursu:", error);
        throw error;
    }
}


export const getCourseName = async (courseId) => {
    try {
        const response = await axios.get(`${BASE_COURSE_API}/name/${courseId}`);
        return response.data;
    } catch (error) {
        console.error("Błąd podczas pobierania nazwy kursu:", error);
        throw error;
    }
};


export const getCourseRating = async (courseId) => {
    try {
        const response = await axios.get(`${BASE_COURSE_API}/rating/${courseId}`);
        return response.data;
    } catch (error) {
        console.error("Błąd podczas pobierania oceny kursu:", error);
        throw error;
    }
};

export const submitCourseRating = async (courseId, studentId, rating) => {
    try {
        const response = await axios.post(`${BASE_COURSE_API}/rating/${courseId}/${studentId}`, { rating });
        return response.data;
    } catch (error) {
        console.error("Błąd podczas przesyłania oceny kursu:", error);
        throw error;
    }
};


export const isUserEnrolledInCourse = async (studentId, courseId) => {
    try {
        const response = await axios.get(`${BASE_COURSE_API}/is_enrolled/${courseId}/${studentId}`);
        return response.data;
    } catch (error) {
        console.error("Błąd podczas sprawdzania, czy użytkownik jest zapisany na kurs:", error);
        throw error;
    }
};


export const getUsersCourseRating = async (studentId, courseId) => {
    try {
        const response = await axios.get(`${BASE_COURSE_API}/rating/${courseId}/${studentId}`);
        return response.data;
    } catch (error) {
        console.error("Błąd podczas pobierania oceny kursu dla użytkownika:", error);
        throw error;
    }
};