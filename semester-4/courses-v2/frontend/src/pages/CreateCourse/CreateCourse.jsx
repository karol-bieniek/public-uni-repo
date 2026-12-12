import React, { useState, useEffect } from "react";
import { useParams, useNavigate } from "react-router-dom";
import "./createCoures.css";
import { TextComponentEditor, ImageComponentEditor, QuizComponentEditor } from "../../components";
import { API_BASE_URL } from "../../config.js";

export default function CreateCourse() {

  const { id } = useParams();

  const defaultQuizContent = JSON.stringify({
    title: "New Quiz",
    exp: 10,
    questions: []
  });


  const [course, setCourse] = useState({
    name: "",
    description: "",
    difficulty: "EASY",
    subjects: [],
    editor_id: 1, // CHANGE TO REAL ID AFTER LOGIN WILL BE MADE
  });

  const [isEditingName, setIsEditingName] = useState(false);
  const [lessons, setLessons] = useState([]);
  const [showLessonModal, setShowLessonModal] = useState(false);
  const [newLessonName, setNewLessonName] = useState("");
  const navigate = useNavigate();

  const [subjectSearch, setSubjectSearch] = useState("");
  const [allSubjects, setAllSubjects] = useState([]);

  const [isEditingSubjects, setIsEditingSubjects] = useState(false);
  const [isEditingDesc, setIsEditingDesc] = useState(false);
  const [editingLessonId, setEditingLessonId] = useState(null);

  const [tempCourseName, setTempCourseName] = useState("");
  const [tempDesc, setTempDesc] = useState("");
  const [tempLessonName, setTempLessonName] = useState("");

  

  useEffect(() => {
    if (course.name) setTempCourseName(course.name);
    if (course.description) setTempDesc(course.description);
  }, [course]);

  const confirmCourseName = async () => {
    try {
      const res = await fetch(`${API_BASE}/courses/rename`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          name: tempCourseName,
          course_id: id
        }),
      });
      
      if (!res.ok) throw new Error("Failed to rename course");
      setCourse({ ...course, name: tempCourseName });
      setIsEditingName(false);
    } catch (err) {
      console.error("Error renaming coures:", err);
    }

  };

  const confirmDescription = async() => {
     try {
      const res = await fetch(`${API_BASE}/courses/desc`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          description: tempDesc,
          course_id: id
        }),
      });
      
      if (!res.ok) throw new Error("Failed to change course description");
      setCourse({ ...course, description: tempDesc });
      setIsEditingDesc(false);
    } catch (err) {
      console.error("Error:", err);
    }
  };

  const startEditingLesson = (lesson) => {
    setEditingLessonId(lesson.id);
    setTempLessonName(lesson.name);
  };

  const confirmLessonRename = async (lessonId) => {
    try {
      const res = await fetch(`${API_BASE}/lesson/rename`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          name: tempLessonName,
          lesson_id: lessonId
        }),
      });
      
      if (!res.ok) throw new Error("Failed to rename lesson");
      updateLessonName(lessonId, tempLessonName);
      setEditingLessonId(null);
    } catch (err) {
      console.error("Error renaming lesson:", err);
    }
  };

  const API_BASE = API_BASE_URL;

  
  useEffect(() => {
    fetchCourseData();
    fetchAllSubjects();
  }, [id]);


  const fetchCourseData = async () => {
    try {
      const res = await fetch(`${API_BASE}/courses/${id}`);
      const data = await res.json();
      setCourse({
        name: data.name || "",
        description: data.description || "",
        difficulty: data.difficulty || "EASY",
        subjects: data.subjects || [], 
        editor_id: data.editor_id
      });
      setLessons(data.lessons || []);
    } catch (err) {
      console.error("Error loading course:", err);
    }
  };

  const fetchAllSubjects = async () => {
    const res = await fetch(`${API_BASE}/subjects`);
    const data = await res.json();
    setAllSubjects(data);
  }
  
  const changeSubjects = async ()=>{
    await fetch(`${API_BASE}/courses/${id}/subjects`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ 
            subjects: course.subjects
          }),
        });
    setIsEditingSubjects(false);
  };

  // When saving, you now send a PUT request to that specific ID
  const saveCourse = async () => {
    await fetch(`${API_BASE}/courses/${id}`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ course_id: id, lessons })
    });
    alert("Course Updated!");
  };

  const deleteCourse = async () => {
    if (window.confirm('Delete this entire course?')) {
      try {
        const res = await fetch(`${API_BASE}/courses/${id}`, {
          method: "DELETE",
          headers: { "Content-Type": "application/json" },

        });
        if (!res.ok) throw new Error("Failed to remove course");
        navigate('/admin-page');
      } catch (err) {
        console.error("Workflow failed:", err);
      }
    }
  };

  // --- LESSON LOGIC ---
  const addLesson =  async () => {
    if (!newLessonName) return;

      try {
      const res = await fetch(`${API_BASE}/lesson`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          name: newLessonName,
          course_id: id
        }),
      });
      
      if (!res.ok) throw new Error("Failed to create lesson");
      const lessonData = await res.json();

      setLessons([...lessons, { id: lessonData.lesson_id, name: newLessonName, components: [] }]);
      setNewLessonName("");
      setShowLessonModal(false);

      
    } catch (err) {
      console.error("Workflow failed:", err);
    }
  };

  const removeLesson = async (id) => {

    try {
      const res = await fetch(`${API_BASE}/lesson/${id}`, {
        method: "DELETE",
        headers: { "Content-Type": "application/json" },

      });
      if (!res.ok) throw new Error("Failed to remove lesson");

      setLessons(lessons.filter((l) => l.id !== id));
    } catch (err) {
      console.error("Workflow failed:", err);
    }
  }

  const updateLessonName = (id, newName) => {
    setLessons(lessons.map(l => l.id === id ? { ...l, name: newName } : l));
  };

  const moveLesson = async (index, direction) => {
    const newLessons = [...lessons];
    const target = index + direction;
    if (target < 0 || target >= lessons.length) return;

    try {
      const res = await fetch(`${API_BASE}/lesson/switch`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          lesson_id_1: newLessons[index].id,
          lesson_id_2: newLessons[target].id
        }),
      });
      
      if (!res.ok) throw new Error("Failed to switch lessons");
      [newLessons[index], newLessons[target]] = [newLessons[target], newLessons[index]];
      setLessons(newLessons);
    } catch (err) {
      console.error("Error:", err);
    }
  };

  // --- COMPONENT LOGIC ---
const addComponent = async (lessonId, type) => {
  try {
    const res = await fetch(`${API_BASE}/component`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ lesson_id: lessonId, type: type }),
    });
    
    const data = await res.json(); // contains component_id and quiz_id

    setLessons(lessons.map(l => {
      if (l.id !== lessonId) return l;

      let initialContent = "";
      if (type === "QUIZ") {
        initialContent = {
          id: data.quiz_id, // Now this isn't null!
          title: "New Quiz",
          exp: 10,
          questions: []
        };
      }

      return { 
        ...l, 
        components: [
          ...l.components, 
          { id: data.component_id, type, content: initialContent }
        ] 
      };
    }));
  } catch (err) {
    console.error(err);
  }
};

  

  const removeComponent = async (lessonId, compId) => {

    try {
      const res = await fetch(`${API_BASE}/component/${compId}`, {
        method: "DELETE",
        headers: { "Content-Type": "application/json" },

      });
      if (!res.ok) throw new Error("Failed to remove component");
      
      setLessons(lessons.map(l => {
        if (l.id !== lessonId) return l;
        return { ...l, components: l.components.filter(c => c.id !== compId) };
      }));

    } catch (err) {
      console.error("Workflow failed:", err);
    }

  };

  const moveComponent = async (lessonId, index, direction) => {
    const lesson = lessons.find(l => l.id === lessonId);
    if (!lesson) return;

    const comps = [...lesson.components];
    const target = index + direction;

    if (target < 0 || target >= comps.length) return;

    try {
      const res = await fetch(`${API_BASE}/component/switch`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          component_id_1: comps[index].id,
          component_id_2: comps[target].id
        }),
      });

      if (!res.ok) {
        throw new Error("Failed to switch components");
      }

      [comps[index], comps[target]] = [comps[target], comps[index]];

      setLessons(prev =>
        prev.map(l =>
          l.id === lessonId
            ? { ...l, components: comps }
            : l
        )
      );

    } catch (err) {
      console.error("Error:", err);
    }
  };

const updateComponentContent = async (lessonId, componentId, newContent) => {
  try {
    const response = await fetch(`${API_BASE}/component/update`, {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        component_id: componentId,
        content: newContent // Sending the raw string/data to the server
      }),
    });

    if (response.ok) {
      setLessons(prevLessons => prevLessons.map(lesson => {
        if (lesson.id === lessonId) {
          return {
            ...lesson,
            components: lesson.components.map(comp => {
              if (comp.id === componentId) {
                let formattedContent;
                if (comp.type === "TEXT") formattedContent = { text: newContent };
                else if (comp.type === "IMAGE") formattedContent = { url: newContent };
                else formattedContent = newContent;

                return { ...comp, content: formattedContent };
              }
              return comp;
            })
          };
        }
        return lesson;
      }));
    }
  } catch (error) {
    console.error("Error updating component:", error);
  }
};

const updateQuizContent = async (lessonId, componentId, newContent) => {
  setLessons(prevLessons => prevLessons.map(lesson => {
    if (lesson.id === lessonId) {
      return {
        ...lesson,
        components: lesson.components.map(comp => 
          comp.id === componentId ? { ...comp, content: newContent } : comp
        )
      };
    }
    return lesson;
  }));
}



  const toggleSubject = (subName) => {
    const current = course.subjects;
    if (current.includes(subName)) {
      setCourse({ ...course, subjects: current.filter(s => s !== subName) });
    } else {
      setCourse({ ...course, subjects: [...current, subName] });
    }
  };

  const filteredSubjects = allSubjects.filter(s => 
    s.subject.toLowerCase().includes(subjectSearch.toLowerCase())
  );

  

  return (
  <div className="course-builder-wrapper">
        
    {/* 1. TOP BAR - FULL WIDTH */}
    <header className="top-navbar">
    {/* Left: Name & Rename */}
        <div className="nav-section-left">
          {isEditingName ? (
            <div className="flex gap-1">
              <input 
                className="lesson-name-input editing" 
                value={tempCourseName} 
                onChange={(e) => setTempCourseName(e.target.value)}
              />
              <button onClick={confirmCourseName} className="btn-confirm-blue">Save</button>
              <button onClick={() => setIsEditingName(false)} className="btn-ghost">✕</button>
            </div>
          ) : (
            <h1 className="course-title editable-text" onClick={() => setIsEditingName(true)}>
              {course.name || "Untitled Course"}
            </h1>
          )}
        </div>

        {/* 2. SUBJECTS (Separated) */}
        <div className="nav-section-subjects">
          {isEditingSubjects ? (
            <div className="subject-popover-container">
              <div className="active-tags-row">
                {course.subjects.map(s => (
                  <span key={s} className="tag active" onClick={() => toggleSubject(s)}>
                    {s} ✕
                  </span>
                ))}
              </div>
              
              <input 
                className="search-input-small"
                placeholder="Search/Add subjects..."
                value={subjectSearch}
                onChange={(e) => setSubjectSearch(e.target.value)}
                autoFocus
              />

              <div className="subject-dropdown-list">
                {filteredSubjects.map(s => (
                  <button 
                    key={s.subject}
                    className={`tag-option ${course.subjects.includes(s.subject) ? 'selected' : ''}`}
                    onClick={() => toggleSubject(s.subject)}
                  >
                    {s.subject}
                  </button>
                ))}
                {subjectSearch && !allSubjects.find(s => s.subject.toLowerCase() === subjectSearch.toLowerCase()) && (
                  <button className="btn-create-sub" onClick={() => toggleSubject(subjectSearch)}>
                    + Create "{subjectSearch}"
                  </button>
                )}
              </div>
              <button className="btn-done" onClick={changeSubjects}>Done</button>
            </div>
          ) : (
            <div className="subject-display-zone" onClick={() => setIsEditingSubjects(true)}>
              <div className="pills-row">
                {course.subjects.map(s => <span key={s} className="subject-pill">{s}</span>)}
                {course.subjects.length === 0 && <span className="text-gray-400">Add Subjects...</span>}
              </div>
              <span className="edit-hint">Click to Edit</span>
            </div>
          )}
        </div>

        {/* 3. DESCRIPTION (Separated) */}
        <div className="nav-section-center-desc">
          <div className="desc-display-zone tooltip-trigger" onClick={() => setIsEditingDesc(true)}>
            <p className="desc-text-preview truncate">
              {course.description || "Add description..."}
            </p>
            
            {/* HOVER POPOVER */}
            <div className="description-hover-popover">
              <strong>Full Description:</strong>
              <p>{course.description || "No description."}</p>
              <span className="click-hint">Click to edit</span>
            </div>
          </div>

          {/* EDIT MODAL - Now anchored to the section */}
          {isEditingDesc && (
            <div className="desc-popover-container">
              <textarea 
                autoFocus
                value={tempDesc}
                onChange={(e) => setTempDesc(e.target.value)}
                className="desc-textarea-large"
              />
              <div className="flex gap-2 mt-2">
                <button onClick={confirmDescription} className="btn-confirm-blue">Accept Change</button>
                <button onClick={() => setIsEditingDesc(false)} className="btn-ghost">Cancel</button>
              </div>
            </div>
          )}
        </div>

    {/* Right: Actions */}
    <div className="nav-section-right">
      <button onClick={() => navigate(-1)} className="back">← Back</button>
      <button onClick={deleteCourse} className="btn-delete">Delete</button>
    </div>
  </header>

      {/* 2. LOWER CONTENT AREA (Sidebar + Canvas) */}
      <div className="main-layout">
        
        {/* SIDEBAR */}
        <aside className="lesson-sidebar">
          <div className="sidebar-header">
            <h2 className="text-xs font-bold text-gray-400 uppercase tracking-widest">Lessons</h2>
          </div>
          <div className="lesson-list">
            {lessons.map((lesson, i) => (
               <div key={lesson.id} className="lesson-nav-item">

                <span className="truncate">{i + 1}. {lesson.name}</span> 
                <div className="flex gap-1">
                  <button onClick={() => moveLesson(i, -1)}>↑</button>
                  <button onClick={() => moveLesson(i, 1)}>↓</button>
                </div>
              </div>
            ))}
            <button className="add-lesson-dashed" onClick={() => setShowLessonModal(true)}>
              + Add Lesson
            </button>
          </div>
        </aside>

        {/* CANVAS */}
        <main className="builder-canvas">
          {lessons.length === 0 && <div className="empty-state">No lessons yet.</div>}

          {lessons.map((lesson, i) => (
            <div key={lesson.id} className="lesson-editor-card">
              <div className="lesson-card-header">
                <div className="flex items-center gap-4">
                  <span className="lesson-badge">{i + 1}</span>
                  {editingLessonId === lesson.id ? (
                    <div className="flex gap-2 items-center flex-1">
                      <input 
                        autoFocus
                        className="lesson-name-input editing"
                        value={tempLessonName}
                        onChange={(e) => setTempLessonName(e.target.value)}
                      />
                      <button onClick={() => confirmLessonRename(lesson.id)} className="btn-confirm-blue">Save</button>
                      <button onClick={() => setEditingLessonId(null)} className="btn-ghost">✕</button>
                    </div>
                  ) : (
                    <h2 
                      className="lesson-name-display editable-text" 
                      onClick={() => startEditingLesson(lesson)}
                    >
                      {lesson.name}
                    </h2>
                  )}
                </div>
                <button onClick={() => removeLesson(lesson.id)} className="text-red-500 text-sm">Delete</button>
              </div>

              <div className="component-actions">
                <button onClick={() => addComponent(lesson.id, "TEXT")}>+ Text</button>
                <button onClick={() => addComponent(lesson.id, "IMAGE")}>+ Image</button>
                <button onClick={() => addComponent(lesson.id, "QUIZ")}>+ Quiz</button>
              </div>

              <div className="components-stack">
                {lesson.components.map((comp, idx) =>  (
                  <div key={comp.id} className="component-item">
                    {comp.type === "IMAGE" ? (
                      <ImageComponentEditor 
                        content={comp.content?.url || ""} 
                        onSave={(newUrl) => updateComponentContent(lesson.id, comp.id, newUrl)} 
                      />
                    ) : comp.type === "TEXT" ? (
                      <TextComponentEditor 
                        content={comp.content?.text || ""} 
                        onSave={(newContent) => updateComponentContent(lesson.id, comp.id, newContent)} 
                      />
                    ) : comp.type === "QUIZ" ? (
                      <QuizComponentEditor 
                        quizData={comp.content} 
                        onSave={(updatedQuiz) => updateQuizContent(lesson.id, comp.id, updatedQuiz)}
                        API_BASE={API_BASE}
                      />
                    ) : (
                      <span>UNKNOWN</span>
                    )}
                        <div className="flex gap-2">
                          <button onClick={() => moveComponent(lesson.id, idx, -1)}>↑</button>
                          <button onClick={() => moveComponent(lesson.id, idx, 1)}>↓</button>
                          <button onClick={() => removeComponent(lesson.id, comp.id)} className="text-red-400">×</button>
                        </div>
                  </div>
                ))}
              </div>
            </div>
          ))}
        </main>
      </div>

      {showLessonModal && (
        <div className="modal-overlay">
          <div className="modal-content">
            <h3>Lesson Name</h3>
            <input autoFocus value={newLessonName} onChange={(e) => setNewLessonName(e.target.value)} className="modal-input" />
            <div className="flex justify-end gap-2">
              <button onClick={() => setShowLessonModal(false)}>Cancel</button>
              <button onClick={addLesson} className="btn-blue">Create</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}