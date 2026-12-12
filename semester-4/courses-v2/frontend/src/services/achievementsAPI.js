import axios from 'axios';
import { API_BASE_URL } from '../config.js';

const BASE_ACHIEVEMENT_API = `${API_BASE_URL}/achievements`;


export const getAllAchievements = async () => {
    try {
        const response = await axios.get(BASE_ACHIEVEMENT_API);
        return response.data;

    } catch (error) {
        console.error("Błąd podczas pobierania osiągnięć:", error);
        throw error;
    }
};


export const getUserAchievements = async (userId) => {
    try {
        const response = await axios.get(`${BASE_ACHIEVEMENT_API}/${userId}`);
        return response.data;

    } catch (error) {
        console.error("Błąd podczas pobierania osiągnięć użytkownika:", error);
        throw error;
    }
};


export const initUserAchievements = async (userId) => {
    try {
        const response = await axios.post(
            `${BASE_ACHIEVEMENT_API}/init/${userId}`
        );

        return response.data;

    } catch (error) {
        console.error("Błąd podczas inicjalizacji osiągnięć:", error);
        throw error;
    }
};


export const updateAchievementProgress = async (
    accountId,
    achievementId,
    delta = 1
) => {
    try {
        const response = await axios.post(
            `${BASE_ACHIEVEMENT_API}/progress`,
            {
                account_id: accountId,
                achievement_id: achievementId,
                delta: delta
            }
        );

        return response.data;

    } catch (error) {
        console.error("Błąd podczas aktualizacji postępu osiągnięcia:", error);
        throw error;
    }
};