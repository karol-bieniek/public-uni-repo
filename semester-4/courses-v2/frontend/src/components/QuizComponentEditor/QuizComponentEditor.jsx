import React, { useState, useEffect, useRef } from "react";
import "./quizEditor.css";
import { EditableText } from "../";

export default function QuizComponentEditor({ quizData, onSave, API_BASE }) {
  const parseData = (data) => {
    const raw = typeof data === "string" ? JSON.parse(data || "{}") : data;
    return {
      id: raw?.id || null,
      title: raw?.title || "New Quiz",
      description: raw?.description || "",
      exp: raw?.exp || 0,
      questions: (raw?.questions || []).map(q => ({
        ...q,
        answers: (q.answers || []).map(a => ({
          id: a.id,
          answere: a.answer || a.answere || "", 
          is_true: a.is_correct !== undefined ? a.is_correct : (a.is_true || false)
        }))
      }))
    };
  };

  const [quiz, setQuiz] = useState(() => parseData(quizData));
  const isInitialMount = useRef(true);

  useEffect(() => {
    const fresh = parseData(quizData);
    if (fresh.id !== quiz.id) {
      setQuiz(fresh);
    }
  }, [quizData?.id]);

  useEffect(() => {
    if (isInitialMount.current) {
      isInitialMount.current = false;
      return;
    }
    onSave(quiz);
  }, [quiz]);

  // --- QUIZ META ---
  const handleQuizMetaChange = async (field, value) => {
    const previousValue = quiz[field];
    setQuiz(prev => ({ ...prev, [field]: value }));

    let endpoint = field === "title" ? "rename" : field === "description" ? "desc" : "exp";
    let body = { [field === "description" ? "desc" : field]: value, quiz_id: quiz.id };

    try {
      const res = await fetch(`${API_BASE}/quiz/${endpoint}`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body)
      });
      if (!res.ok) throw new Error("Failed");
    } catch (err) {
      setQuiz(prev => ({ ...prev, [field]: previousValue }));
    }
  };

  // --- QUESTIONS ---
  const addQuestion = async () => {
    try {
      const res = await fetch(`${API_BASE}/quiz/question`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ type: "MULTY", question: "New Question", quiz_id: quiz.id })
      });
      const data = await res.json();

      setQuiz(prev => ({
        ...prev,
        questions: [...prev.questions, { id: data.quiz_id, type: "MULTY", question: "New Question", answers: [] }]
      }));
    } catch (err) { console.error(err); }
  };

  const updateQuestionText = async (qId, newText) => {
    const prevQuestions = quiz.questions;
    setQuiz(prev => ({
      ...prev,
      questions: prev.questions.map(q => q.id === qId ? { ...q, question: newText } : q)
    }));

    try {
      await fetch(`${API_BASE}/quiz/question`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: newText, question_id: qId })
      });
    } catch (err) {
      setQuiz(prev => ({ ...prev, questions: prevQuestions }));
    }
  };

  const updateQuestionType = async (qId, newType) => {
    try {
      const res = await fetch(`${API_BASE}/quiz/question/type`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ type: newType, question_id: qId })
      });
      
      const data = await res.json();
      
      // Map returned backend answers array structure safely back to React schema
      const updatedAnswers = (data.answers || []).map(a => ({
        id: a.id,
        answere: a.answer || a.answere || "",
        is_true: a.is_correct !== undefined ? a.is_correct : (a.is_true || false)
      }));

      setQuiz(prev => ({
        ...prev,
        questions: prev.questions.map(q => q.id === qId 
          ? { ...q, type: newType, answers: updatedAnswers } 
          : q
        )
      }));
    } catch (err) {
      console.error("Failed to alter question type:", err);
    }
  };

  const deleteQuestion = async (qId) => {
    const prevQuestions = quiz.questions;
    setQuiz(prev => ({ ...prev, questions: prev.questions.filter(q => q.id !== qId) }));

    try {
      const res = await fetch(`${API_BASE}/quiz/question/${qId}`, { method: "DELETE" });
      if (!res.ok) throw new Error("Delete failed");
    } catch (err) {
      setQuiz(prev => ({ ...prev, questions: prevQuestions }));
    }
  };

  // --- ANSWERS ---
  const addAnswer = async (qId) => {
    try {
      const res = await fetch(`${API_BASE}/quiz/answere`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ answere: "New Answer", question_id: qId, is_true: false })
      });
      const data = await res.json();
      setQuiz(prev => ({
        ...prev,
        questions: prev.questions.map(q => q.id === qId 
          ? { ...q, answers: [...(q.answers || []), { id: data.answere_id, answere: "New Answer", is_true: false }] } 
          : q)
      }));
    } catch (err) { console.error(err); }
  };

  const updateAnswerText = async (qId, aId, newText) => {
    setQuiz(prev => ({
      ...prev,
      questions: prev.questions.map(q => q.id === qId ? { 
        ...q, 
        answers: q.answers.map(a => a.id === aId ? { ...a, answere: newText } : a) 
      } : q)
    }));

    await fetch(`${API_BASE}/quiz/answere`, {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ answere: newText, answere_id: aId })
    });
  };

  const toggleAnswerCorrect = async (qId, aId, currentVal) => {
    const newVal = !currentVal;
    
    // Optimistically update UI
    setQuiz(prev => ({
      ...prev,
      questions: prev.questions.map(q => {
        if (q.id !== qId) return q;
        return {
          ...q,
          answers: q.answers.map(a => {
            if (q.type === "SINGLE") {
              // If single mode, check the selected radio and clear all others
              return { ...a, is_true: a.id === aId };
            }
            // If multiple mode, act like a classic toggle checkbox
            return a.id === aId ? { ...a, is_true: newVal } : a;
          })
        };
      })
    }));

    await fetch(`${API_BASE}/quiz/answere/correct`, {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ answere_id: aId })
    });
  };

  const deleteAnswer = async (qId, aId) => {
    const prevQuestions = [...quiz.questions];
    setQuiz(prev => ({
      ...prev,
      questions: prev.questions.map(q => q.id === qId ? { ...q, answers: q.answers.filter(a => a.id !== aId) } : q)
    }));

    try {
      const res = await fetch(`${API_BASE}/quiz/answere/${aId}`, { method: "DELETE" });
      if (!res.ok) throw new Error();
    } catch (err) {
      setQuiz(prev => ({ ...prev, questions: prevQuestions }));
      alert("Could not delete answer.");
    }
  };

  return (
    <div className="quiz-editor-box">
      <div className="quiz-meta-grid">
        <div className="quiz-title-section">
          <label>Quiz Title</label>
          <EditableText value={quiz.title} onSave={(val) => handleQuizMetaChange('title', val)} label="title" />
        </div>
        <div className="exp-input-wrap">
          <input type="number" value={quiz.exp} onChange={(e) => handleQuizMetaChange('exp', parseInt(e.target.value) || 0)} />
          <span>EXP</span>
        </div>
        <div className="quiz-desc-section">
          <label>Description</label>
          <EditableText value={quiz.description} onSave={(val) => handleQuizMetaChange('description', val)} label="description" isTextArea={true} />
        </div>
      </div>

      <div className="quiz-questions-container">
        {quiz.questions.map((q) => (
          <div key={q.id} className="q-card">
            <div className="q-header">
              <select value={q.type} className="q-type-select" onChange={(e) => updateQuestionType(q.id, e.target.value)}>
                <option value="SINGLE">Single Choice</option>
                <option value="MULTY">Multiple Choice</option>
                <option value="TEXT">Text Answer</option>
              </select>
              <div className="q-text-flex">
                <EditableText value={q.question} onSave={(val) => updateQuestionText(q.id, val)} label="question" />
              </div>
              <button onClick={() => deleteQuestion(q.id)} className="btn-del">Delete</button>
            </div>
            
            <div className="ans-list">
              {(q.answers || []).map(ans => (
                <div key={ans.id} className="ans-item">
                   {q.type === "SINGLE" && (
                     <input 
                       type="radio" 
                       name={`question-${q.id}`} 
                       checked={ans.is_true} 
                       onChange={() => toggleAnswerCorrect(q.id, ans.id, ans.is_true)} 
                     />
                   )}
                   {q.type === "MULTY" && (
                     <input 
                       type="checkbox" 
                       checked={ans.is_true} 
                       onChange={() => toggleAnswerCorrect(q.id, ans.id, ans.is_true)} 
                     />
                   )}
                   <EditableText value={ans.answere} onSave={(val) => updateAnswerText(q.id, ans.id, val)} label="answer" />
                   <button onClick={() => deleteAnswer(q.id, ans.id)} className="btn-del-mini">×</button>
                </div>
              ))}
              
              {/* Conditional Rendering: Only show button if type is NOT TEXT */}
              {q.type !== "TEXT" && (
                <button onClick={() => addAnswer(q.id)} className="btn-add-ans">+ Add Answer</button>
              )}
            </div>
          </div>
        ))}
        <button onClick={addQuestion} className="btn-add-q">+ Add Question</button>
      </div>
    </div>
  );
}