  import React, { useState, useEffect } from "react";
  import { Link } from "react-router-dom";
  import { CourseFilters, RegisterToCourseModal } from "../../components";

  import { getUserById } from '../../services';
  import { API_BASE_URL } from '../../config.js';
  import { useNavigate } from 'react-router-dom';

  import "./admin.css"; 

  export default function Admin() {
    const navigate = useNavigate();
    const [accounts, setAccounts] = useState([]);
    const [courses, setCourses] = useState([]);
    const [applications, setApplications] = useState([]);
    const [searchQuery, setSearchQuery] = useState("");
    const [courseSearchQuery, setCourseSearchQuery] = useState("");
    const [leftView, setLeftView] = useState("accounts");

    const [filteredAccounts, setFilteredAccounts] = useState([]);
    const [showAccountModal, setShowAccountModal] = useState(false);
    const [selectedAccount, setSelectedAccount] = useState(null);

    const [allSubjects, setAllSubjects] = useState([]); // From DB
    const [subjectSearch, setSubjectSearch] = useState("");
    const [selectedSubjects, setSelectedSubjects] = useState([]);
    const [newSubjectName, setNewSubjectName] = useState("");

    const [filteredCourses, setFilteredCourses] = useState([]);
    const [showEnrollView, setShowEnrollView] = useState(false);


    const [showCourseModal, setShowCourseModal] = useState(false);

    const [currentUser, setUser] = useState({});

    const loggedUser = JSON.parse(
        localStorage.getItem("user")
    );

    const API_BASE = API_BASE_URL;

    const currentAccountId = loggedUser?.id;

    useEffect(() => {
        fetchAccount();
    }, [currentAccountId]);

    const [newCourse, setNewCourse] = useState({
      name: "",
      description: "",
      difficulty: "EASY",
      subjects: [],
      editor_id: currentAccountId,
    });

    const formatDate = (dateString) => {
      if (!dateString) return "N/A";
      const date = new Date(dateString);
      return date.toISOString().split('T')[0]; 
    };

    useEffect(() => {
      if(currentUser.role === "USER") return;
      if (currentUser.role === "ADMIN") {
        fetchAccounts();
        fetchApplications();
      }
      fetchCourses();
      fetchSubjects();
    }, [currentUser.id]);

    useEffect(() => {
      if(!accounts) return;
  const filtered = accounts.filter(acc => {
    const username = acc.username ? acc.username.toLowerCase() : "";
    const email = acc.email ? acc.email.toLowerCase() : "";
    const query = searchQuery.toLowerCase();
    
    return username.includes(query) || email.includes(query);
  });
  setFilteredAccounts(filtered);
}, [searchQuery, accounts]);

    const fetchAccount = async () => {
      const res = await fetch(`${API_BASE}/accounts/${currentAccountId}`);
      const data = await res.json();
      setUser(data);
    };

    const fetchAccounts = async () => {
      const res = await fetch(`${API_BASE}/accounts/exclude/${currentAccountId}`);
      const data = await res.json();
      setAccounts(data);
    };

    const fetchCourses = async () => {
      try {
        const API_CALL = currentUser.role === "ADMIN" 
          ? `${API_BASE}/courses` 
          : `${API_BASE}/courses/editor/${currentAccountId}`;
    const res = await fetch(API_CALL);
    const data = await res.json();
    if (data && !Array.isArray(data)) {
      setCourses([data]); 
    } else {
      setCourses(data || []);
    }
  } catch (err) {
    console.error("Failed to fetch courses:", err);
    setCourses([]); 
  }
    };

    const fetchSubjects = async () => {
      const res = await fetch(`${API_BASE}/subjects`);
      const data = await res.json();
      setAllSubjects(data); 
    };

    const fetchApplications = async () => {
    try {
      const res = await fetch(`${API_BASE}/application/pending`);
      const data = await res.json(); 
      setApplications(data);
    } catch (err) {
      console.error("Failed to fetch applications:", err);
    }
  };

  const handleApplicationStatus = async (applicationId, status, role) => {

    try {
      const res = await fetch(`${API_BASE}/application/status`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ 
          application_id: applicationId, 
          status: status,
          new_role: role
        }),
      });

      if (res.ok) {
        setApplications(prev => prev.filter(app => app.id !== applicationId));
      }
    } catch (err) {
      console.error("Failed to update status:", err);
    }
  };

    const toggleSubject = (subName) => {
      if (selectedSubjects.find(s => s.subject === subName)) {
        setSelectedSubjects(selectedSubjects.filter(s => s.subject !== subName));
      } else {
        setSelectedSubjects([...selectedSubjects, { subject: subName }]);
      }
    };

    const handleAddNewSubject = () => {
      if (subjectSearch && !selectedSubjects.find(s => s.subject === subjectSearch)) {
        toggleSubject(subjectSearch);
        setSubjectSearch(""); 
      }
    };

    const handleCreateCourse = async () => {
      try {
        const res = await fetch(`${API_BASE}/courses`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(newCourse),
        });
        
        if (!res.ok) throw new Error("Failed to create course");
        const courseData = await res.json();

        await fetch(`${API_BASE}/courses/${courseData.course_id}/subjects`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ 
            subjects: selectedSubjects.map(s => s.subject)
          }),
        });

        fetchCourses();
        setShowCourseModal(false);
        setSelectedSubjects([]);
        setNewCourse({ name: "", description: "", difficulty: "EASY", editor_id: 1 });
        window.location.href = `/create-course/${courseData.course_id}`;
        
      } catch (err) {
        console.error("Workflow failed:", err);
      }
    };


    const handleRemoveCourse = async (courseId) => {
      if (window.confirm('Delete this entire course?')) {
        try {
          const res = await fetch(`${API_BASE}/courses/${courseId}`, {
            method: "DELETE",
            headers: { "Content-Type": "application/json" },

          });
          if (!res.ok) throw new Error("Failed to remove course");
          setCourses(prevCourses => {
            const updatedList = prevCourses.filter(course => {
              const actualId = course.id || course.course_id;
              return String(actualId) !== String(courseId);
            });
          });

          fetchCourses();
          
        } catch (err) {
          console.error("Workflow failed:", err);
        }
      }
    };


    const handleDeleateAccount = async (accountId) => {
      if (window.confirm('Delete this account?')) {
        try {
          const res = await fetch(`${API_BASE}/accounts/${accountId}`, {
            method: "DELETE",
            headers: { "Content-Type": "application/json" },

          });
          if (!res.ok) throw new Error("Failed to remove account");
          setAccounts(prevAccounts => {
            const updatedList = prevAccounts.filter(accounts => {
              const actualId = accounts.id || accounts.account_id;
              return String(actualId) !== String(accountId);
            });
          });

          fetchAccounts();
          
        } catch (err) {
          console.error("Workflow failed:", err);
        }
      }
    };

    const handleEditAccount = (account) => {
      setSelectedAccount(account);
      setShowAccountModal(true);
    };

    const updateAccountRole = async (accountId, newRole) => {
      try {
        const res = await fetch(`${API_BASE}/accounts/promote`, {
          method: "PATCH",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ role: newRole, "account_id": accountId }),
        });
        if (res.ok) {
          fetchAccounts();
          setShowAccountModal(false);
        }
      } catch (err) {
        console.error("Update failed", err);
      }
    };
    const closeAccountModal = () => {
      setShowAccountModal(false);
      setShowEnrollView(false);
      setSelectedAccount(null);
    };


    const filteredSubjects = allSubjects.filter(s => 
      s.subject.toLowerCase().includes(subjectSearch.toLowerCase())
    );

    const logout = () => { window.location.href = "/"; };

    if (!currentUser.id) {
      return (
        <div className="admin-container">
          <p>Loading user data...</p>
        </div>
      );
    }

    return (
      <div className="admin-container">
        <header className="admin-header">
          <h1>{currentUser.role === "ADMIN" ? "Admin Dashboard" : "Editor Workspace"}</h1>
          <div className="header-actions">
            <Link to="/user-page" style={{ marginRight: '1rem' }}>My Page</Link>
            <button onClick={logout} className="btn-logout">Logout</button>
          </div>
        </header>

        {currentUser.role === "USER" ? (
          <div className="access-denied">
            <h2>Access Denied</h2>
            <p>You do not have permission to view this page.</p>
          </div>
        ) : (

        <div className={`admin-content ${currentUser.role !== "ADMIN" ? "single-column-layout" : ""}`}>
          
          {/* LEFT COLUMN */}
          {currentUser.role === "ADMIN" && (
          <div className="column">
            <div className="toggle-bar">
              <button 
                className={`toggle-btn ${leftView === 'accounts' ? 'active' : ''}`}
                onClick={() => setLeftView("accounts")}
              >
                Accounts
              </button>
              <button 
                className={`toggle-btn ${leftView === 'applications' ? 'active' : ''}`}
                onClick={() => setLeftView("applications")}
              >
                Applications
              </button>
            </div>

            {leftView === "accounts" ? (
            <div className="view-section">
              <div className="search-group">
                <input 
                  className="search-input"
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  placeholder="Search by username or email..." 
                />
              </div>
              {filteredAccounts.map(acc => (
                <div key={acc.id} className="item-card">
                  <div className="acc-brief">
                    <strong>{acc.username}</strong>
                    <small style={{display: 'block', color: '#666'}}>{acc.role}</small>
                  </div>
                  <div className="item-actions">
                    <button className="btn-ghost" onClick={() => handleEditAccount(acc)}>Edit</button>
                    <button className="btn-ghost" style={{color: 'red'}} onClick={() => handleDeleateAccount(acc.id)}>Remove</button>
                  </div>
                </div>
              ))}
            </div>
          ) : (
              <div className="view-section">
                <h3>Pending Applications</h3>
                {applications.map(app => (
                <div key={app.id} className="item-card application-card">
                  <div className="app-info">
                    <div className="user-tooltip-container">
                      <strong className="hover-username">{app.username}</strong>
                      
                      {/* TOOLTIP CONTENT - NOW POSITIONED BELOW */}
                      <div className="tooltip-content tooltip-below">
                        <div className="tooltip-header">
                          <img 
                            src={app.imageurl || 'https://via.placeholder.com/40'} 
                            alt="profile" 
                            className="tooltip-avatar"
                          />
                          <div>
                            <p className="tooltip-name">{app.username}</p>
                            <p className="tooltip-role">{app.role}</p>
                          </div>
                        </div>
                        <hr />
                        <p><strong>Email:</strong> {app.email}</p>
                        <p><strong>Level:</strong> {app.lvl} <small>(Exp: {app.exp})</small></p>
                      </div>
                    </div>

                    <span className="app-type-tag">{app.type}</span>
                    <small>Applied: {formatDate(app.data)}</small>
                  </div>
                  
                  <div className="item-actions">
                    <button className="btn-primary" onClick={() => handleApplicationStatus(app.id, 'ACCEPTED', app.type)}>Accept</button>
                    <button className="btn-ghost" style={{color: '#ef4444'}} onClick={() => handleApplicationStatus(app.id, 'REJECTED', app.type)}>Decline</button>
                  </div>
                </div>
              ))}
              </div>
            )}
          </div>
          )}

          {/* RIGHT COLUMN */}

          <div className="column">
            <div className="column-header" style={{display: 'flex', justifyContent: 'space-between', marginBottom: '1rem'}}>
              <h2>{currentUser.role === "ADMIN" ? "All Platform Courses" : "My Courses"}</h2>
              <button className="btn-primary" onClick={() => setShowCourseModal(true)}>+ Add Course</button>
            </div>

            {/* NEW FILTER COMPONENT */}
            <CourseFilters 
              courses={courses} 
              allSubjects={allSubjects} 
              onFilterResults={(results) => setFilteredCourses(results)} 
            />

            {/* Map through filteredCourses instead of courses */}
{filteredCourses.map(course => (
            <div key={course.id || course.course_id} className="item-card course-list-card">
              <div className="course-main-details">
                <strong>{course.name}</strong>
                
                {/* DISPLAY STATS PANEL FOR RATING & POPULARITY */}
                <div className="course-stats-bar" style={{ display: 'flex', gap: '15px', margin: '5px 0', fontSize: '0.85rem', color: '#555' }}>
                  <span title="Average Rating">
                    ⭐ {course.avg_rating ? Number(course.avg_rating).toFixed(1) : "0.0"}
                  </span>
                  <span title="Active Enrolled Students">
                    👥 {course.popularity || 0} students
                  </span>
                  <span className={`diff-tag ${course.difficulty?.toLowerCase()}`} style={{ fontSize: '0.75rem', fontWeight: 'bold' }}>
                    {course.difficulty}
                  </span>
                </div>

                <div className="tag-container" style={{ display: 'flex', gap: '5px', flexWrap: 'wrap', marginTop: '5px' }}>
                    {course.subjects?.map((subjectName) => (
                      <span key={subjectName} className="mini-tag">
                        {subjectName}
                      </span>
                    ))}
                </div>
              </div>

              <div className="item-actions">
                <Link to={`/create-course/${course.id || course.course_id}`} className="btn-ghost">Edit</Link>
                <button className="btn-ghost" style={{color: 'red'}} onClick={() => handleRemoveCourse(course.id || course.course_id)}>Remove</button>
              </div>
            </div>
          ))}
          </div>

        </div>
        )}

        {showCourseModal && (
          <div className="modal-overlay">
            <div className="modal-content" style={{width: '500px'}}>
              <h2>Create New Course</h2>
              
              <div className="form-group">
                <input 
                  placeholder="Course Name" 
                  className="search-input"
                  value={newCourse.name}
                  onChange={(e) => setNewCourse({...newCourse, name: e.target.value})}
                />
                
                <textarea 
                  placeholder="Description" 
                  className="search-input"
                  value={newCourse.description}
                  onChange={(e) => setNewCourse({...newCourse, description: e.target.value})}
                />

                <select 
                  className="search-input"
                  value={newCourse.difficulty}
                  onChange={(e) => setNewCourse({...newCourse, difficulty: e.target.value})}
                >
                  <option value="EASY">EASY</option>
                  <option value="MEDIUM">MEDIUM</option>
                  <option value="HARD">HARD</option>
                </select>

                {/* SUBJECT SELECTOR SECTION */}
                <div className="subject-selector">
                  <label>Subjects</label>
                  
                  {/* Selected Tags */}
                  <div className="selected-tags">
                    {selectedSubjects.map((s) => (

                      <span key={s.subject} className="tag active" onClick={() => toggleSubject(s.subject)}>
                        {s.subject} ✕
                      </span>
                    ))}
                  </div>

                  {/* Search & List */}
                  <input 
                    placeholder="Search/Add Subjects..." 
                    className="search-input"
                    value={subjectSearch}
                    onChange={(e) => setSubjectSearch(e.target.value)}
                  />
                  
                  <div className="subject-scroll-list">
                    {filteredSubjects.map((s) => (
                      <button 
                        key={s.subject} 
                        className={`tag-option ${selectedSubjects.find(sel => sel.subject === s.subject) ? 'selected' : ''}`}
                        onClick={() => toggleSubject(s.subject)}
                      >
                        {s.subject}
                      </button>
                    ))}
                    
                    {subjectSearch && !allSubjects.find(s => s.subject.toLowerCase() === subjectSearch.toLowerCase()) && (
                      <button 
                        key="add-new-button" 
                        className="btn-create-sub" 
                        onClick={handleAddNewSubject}
                      >
                        + Add "{subjectSearch}"
                      </button>
                    )}
                  </div>
                </div>

                <div className="modal-footer">
                  <button className="btn-primary" onClick={handleCreateCourse}>Add Course</button>
                  <button className="btn-ghost" onClick={() => setShowCourseModal(false)}>Cancel</button>
                </div>
              </div>
            </div>
          </div>
        )}

{showAccountModal && selectedAccount && (
  <div className="modal-overlay">
    <div 
      className={`modal-content account-management-modal ${showEnrollView ? 'enrolling-mode' : ''}`}
      style={{
        width: showEnrollView ? '950px' : '650px',
        height: showEnrollView ? '85vh' : '460px',
        transition: 'width 0.25s ease, height 0.25s ease',
        display: 'flex',
        flexDirection: 'row',
        padding: '0',
        overflow: 'hidden'
      }}
    >
      {!showEnrollView ? (
        <>
          {/* LEFT SIDE: INFO */}
          <div className="modal-info-section">
            <img 
              src={selectedAccount.imageurl || 'https://via.placeholder.com/80'} 
              alt="User" 
              className="modal-profile-img" 
            />
            <div className="info-details">
              <h3>{selectedAccount.username || "Unknown User"}</h3>
              <p className="role-badge">{selectedAccount.role}</p>
              <hr />
              <p><strong>Email:</strong> {selectedAccount.email || "No Email Provided"}</p>
              <p><strong>Level:</strong> {selectedAccount.lvl ?? 0}</p>
            </div>
          </div>

          {/* RIGHT SIDE: ACTIONS */}
          <div className="modal-action-section">
            <button className="btn-action-primary" onClick={() => setShowEnrollView(true)}>
              Enrol Course
            </button>
            <button className="btn-action-ghost" onClick={() => navigate('/user-page/chat')}>
              Send Message
            </button>

            <div className="role-management">
              {selectedAccount.role === 'USER' && (
                <button className="btn-action-ghost" onClick={() => updateAccountRole(selectedAccount.id, 'EDITOR')}>
                  Set as Editor
                </button>
              )}
              {(selectedAccount.role === 'USER' || selectedAccount.role === 'EDITOR') && (
                <button className="btn-action-ghost" onClick={() => updateAccountRole(selectedAccount.id, 'ADMIN')}>
                  Set as Admin
                </button>
              )}
            </div>

            <button className="btn-cancel" onClick={closeAccountModal}>Cancel</button>
          </div>
        </>
      ) : (
        /* THE ENROLLMENT COMPONENT CONTAINER */
        <div className="enroll-view-container">
            <button 
                className="btn-back" 
                onClick={() => setShowEnrollView(false)}
            >
                ✕ Back to Info
            </button>
            
            <RegisterToCourseModal 
                studentId={selectedAccount.id} 
                onEnrolled={(course) => {
                    console.log(`Enrolled in ${course.name}`);
                }} 
            />
        </div>
      )}
    </div>
  </div>
)}
      </div>
    );
  }