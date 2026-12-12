import axios from 'axios';
import { API_BASE_URL } from '../config.js';

const BASE_SUBJECT_API = `${API_BASE_URL}/subjects`;

export const getAllSubjects = async (lessonId) => {
    try {
        const response = await axios.get(`${BASE_SUBJECT_API}`);
        return response.data;

    } catch (error) {
        console.error("Błąd podczas pobierania tematów:", error);
        throw error;
    }
};