import axios from 'axios';
import { API_BASE_URL } from '../config.js';

const BASE_APPLICATION_API = `${API_BASE_URL}/application`;



export const sendApplication = async (data) => {
    try {
        await axios.post(`${BASE_APPLICATION_API}`, data);
    } catch (error) {
        if (error.response && error.response.data && error.response.data.error) {
            throw new Error(error.response.data.error);
        }
        throw new Error("Wystąpił błąd podczas wysyłania wniosku.");
    }
};

export const getApplicationForUser = async (userId) => {
    try {
        await axios.put(`${BASE_APPLICATION_API}/get/${userId}`);
    } catch (error) {
        console.error("Nie udało się pobrać zgłoszeń", error);
        throw error;
    }
};