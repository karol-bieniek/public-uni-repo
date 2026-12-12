// Logika zapytań do serwera (np. fetch, axios)

import axios from 'axios';
import { API_BASE_URL } from '../config.js';

const BASE_ACCOUNT_API = `${API_BASE_URL}/accounts`;

export const getUserById = async (accountId) => {
    try {
        const response = await axios.get(`${BASE_ACCOUNT_API}/${accountId}`);
        return response.data; // Axiost automatycznie parsuje na JSON

    } catch (error) {
        // Axios automatycznie "łapie" błędy HTTP (np. 404, 500)
        console.error("Błąd podczas pobierania użytkownika:", error);
        throw error;
    }
};


export const getUsernameById = async (accountId) => {
    try {
        const response = await axios.get(`${BASE_ACCOUNT_API}/${accountId}`);
        return response.data.username; // Axiost automatycznie parsuje na JSON

    } catch (error) {
        // Axios automatycznie "łapie" błędy HTTP (np. 404, 500)
        console.error("Błąd podczas pobierania użytkownika:", error);
        throw error;
    }
};

export const registerUser = async (data) => {
    try {
        const response = await axios.post(`${BASE_ACCOUNT_API}`, data);
        return response.data;
    } catch (error) {
        console.error("Błąd podczas rejestracji:", error);
        throw error;
    }
};

export const loginUser = async (email, password) => {
    try {
        const response = await axios.post(
            `${BASE_ACCOUNT_API}/login`,
            {
                email,
                password
            }
        );

        return response.data;
    } catch (error) {
        console.error("Błąd logowania:", error);
        throw error;
    }
};

export const updateUserData = async (accountId, userDataForm) => {
    try {
        const response = await axios.patch(`${BASE_ACCOUNT_API}/patch/${accountId}`, userDataForm);
        return response.data;
    } catch (error) {
        console.error("Błąd aktualizacji danych użytkownika:", error);
        throw error;
    }
}


export const add_exp = async (accountId, exp) => {
    try {
        const response = await axios.patch(`${BASE_ACCOUNT_API}/${accountId}/exp`, { amount: exp });
        return response.data;
    } catch (error) {
        console.error("Błąd podczas dodawania exp:", error);
        throw error;
    }
}