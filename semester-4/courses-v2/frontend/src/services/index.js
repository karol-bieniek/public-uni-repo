export { getCoursesForStudent, getCourseElements, getAvaliableCoursesToRegister, unenrollStudentFromCourse, enrollStudentToCourse, getCourseName, getCourseRating, submitCourseRating, isUserEnrolledInCourse, getUsersCourseRating } from './courseAPI.js'
export {  getUserById, getUsernameById, updateUserData, add_exp } from './userAPI.js'
export { getLessonDetails, getLessonsInCourse, getLessonName, toggleLesson } from './lessonAPI.js'

export { getCommentsByLessonOrCourseId, getCommentsForCourse, getCommentsForLesson, addCommentToLessonOrCourse, addCommentToCourse, addCommentToLesson, deleteComment } from './commentAPI.js'
export { getAllSubjects } from './subjectAPI.js'
export { getQuizzesForUser, getQuizDetails, getQuizQuestionDetails, submitQuizResult } from './quizAPI.js'
export { getCompletedLessons, getQuizCompletionStatus, getCourseCompletionStatus } from './statisticsAPI.js'
export { sendApplication, getApplicationForUser } from './applicationAPI.js'
export { getAllAchievements, getUserAchievements, initUserAchievements, updateAchievementProgress } from './achievementsAPI.js';