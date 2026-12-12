import axios from 'axios';
import { API_BASE_URL } from '../config.js';

const BASE_ACCOUNT_API = `${API_BASE_URL}/statistics`;


export const getCompletedLessons = async (userId) => {
    try {
        const response = await axios.get(`${BASE_ACCOUNT_API}/lessons/${userId}`);
        return response.data.completed_lessons;
    } catch (error) {
        console.error('Error fetching completed lessons:', error);
        throw error;
    }
};


export const getQuizCompletionStatus = async (userId, quizId) => {
    try {
        const response = await axios.get(`${BASE_ACCOUNT_API}/quizzes/${userId}/${quizId}`);
        return response.data.result;
    } catch (error) {
        console.error('Error fetching quiz completion status:', error);
        throw error;
    }
};


export const getCourseCompletionStatus = async (userId, courseId) => {
    try {
        const response = await axios.get(`${BASE_ACCOUNT_API}/courses/${userId}/${courseId}`);
        return response.data.result;
    } catch (error) {
        console.error('Error fetching course completion status:', error);
        throw error;
    }
};