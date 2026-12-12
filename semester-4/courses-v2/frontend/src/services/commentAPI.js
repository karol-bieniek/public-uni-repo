import axios from "axios";
import { API_BASE_URL } from '../config.js';

const BASE_COMMENT_API = `${API_BASE_URL}/comments`;

export const getCommentsByLessonOrCourseId = async (lessonOrCourseId, isLesson) => {
    try {
        const response = await axios.get(`${BASE_COMMENT_API}/${lessonOrCourseId}`, {
            params: { is_lesson: isLesson }
        });
        return response.data;
    } catch (error) {
        console.error("Błąd podczas pobierania komentarzy:", error);
        throw error;
    }
};

export const getCommentsForCourse = async (courseId) => {
    return getCommentsByLessonOrCourseId(courseId, false);
};

export const getCommentsForLesson = async (lessonId) => {
    return getCommentsByLessonOrCourseId(lessonId, true);
};

export const addCommentToLessonOrCourse = async (lessonOrCourseId, isLesson, account_id, text) => {
    try {
        const response = await axios.post(`${BASE_COMMENT_API}`, {
            text,
            account_id,
            lesson_or_course_id: lessonOrCourseId,
            is_lesson: isLesson,
        });
        return response.data;
    } catch (error) {
        console.error("Błąd podczas dodawania komentarza:", error);
        throw error;
    }
};

export const addCommentToCourse = async (courseId, account_id, text) => {
    return addCommentToLessonOrCourse(courseId, false, account_id, text);
};

export const addCommentToLesson = async (lessonId, account_id, text) => {
    return addCommentToLessonOrCourse(lessonId, true, account_id, text);
};

export const deleteComment = async (commentId) => {
    try {
        await axios.delete(`${BASE_COMMENT_API}/${commentId}`);
    } catch (error) {
        console.error("Błąd podczas usuwania komentarza:", error);
        throw error;
    }
};