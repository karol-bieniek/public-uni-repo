
// import './App.css'

import { Routes, Route, Link } from 'react-router-dom';
import { Register, Login, HomePage, User, Admin, CreateCourse, Course, Forum, Comment, Statistics, Achievements, Chat } from './pages'

import { useState } from 'react'



function App() {

  return (
    <>
      <main>
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/user-page" element={<User />} />
          <Route path="/user-page/course/:studentCourseId" element={<Course />} />
          <Route path="/admin-page" element={<Admin />} />
          <Route path="/create-course/:id" element={<CreateCourse />} />
          <Route path="/user-page/forum" element={<Forum />} />
          <Route path="/user-page/chat" element={<Chat />} />
          <Route path="/user-page/course/:id/comments" element={<Comment />} />
          <Route path="/user-page/course/:courseId/:lessonId/comments" element={<Comment />} />
          <Route path="/user-page/forum" element={<Forum />} />
          <Route path="/user-page/course/:id/comments" element={<Comment />} />
          <Route path="/user-page/course/:courseId/:lessonId/comments" element={<Comment />} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          <Route path="/statistics" element={<Statistics />} />
          <Route path="/achievements" element={<Achievements/>} />
        </Routes>
      </main>
    </>
  )
}

export default App
