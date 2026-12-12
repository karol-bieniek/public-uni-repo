import React, { useState, useEffect } from "react";
import "./courseFilters.css";

const CourseFilters = ({ courses, allSubjects, onFilterResults }) => {
  const [isOpen, setIsOpen] = useState(false);
  const [query, setQuery] = useState("");

  const [selectedSubjects, setSelectedSubjects] = useState([]);
  const [diff, setDiff] = useState("All");

  const [popRange, setPopRange] = useState({ min: "", max: "" });
  const [rateRange, setRateRange] = useState({ min: "", max: "" });

  const toggleSubject = (sub) => {
    setSelectedSubjects(prev =>
      prev.includes(sub) ? prev.filter(s => s !== sub) : [...prev, sub]
    );
  };

 useEffect(() => {
    if(!courses) return;
    let filtered = courses.filter((c) => {
      // 1. Text Search
      const matchesQuery = c.name.toLowerCase().includes(query.toLowerCase()) ||
                          c.description?.toLowerCase().includes(query.toLowerCase());

      // 2. Multi-Subject Tag Filter
      const matchesSubjects = selectedSubjects.length === 0 ||
                             selectedSubjects.every(s => c.subjects?.includes(s));

      // 3. Difficulty
      const matchesDiff = diff === "All" || c.difficulty === diff;

      // 4. Popularity Range (Ensuring proper numeric evaluations)
      const p = Number(c.popularity) || 0;
      const minPop = popRange.min !== "" ? Number(popRange.min) : null;
      const maxPop = popRange.max !== "" ? Number(popRange.max) : null;

      const matchesPop = (minPop === null || p >= minPop) &&
                         (maxPop === null || p <= maxPop);

      // 5. Rating Range FIXED: Changed c.rating to c.avg_rating & safe float parsing
      const r = Number(c.avg_rating) || 0;
      const minRate = rateRange.min !== "" ? parseFloat(rateRange.min) : null;
      const maxRate = rateRange.max !== "" ? parseFloat(rateRange.max) : null;

      const matchesRate = (minRate === null || r >= minRate) &&
                          (maxRate === null || r <= maxRate);

      return matchesQuery && matchesSubjects && matchesDiff && matchesPop && matchesRate;
    });

    onFilterResults(filtered);
  }, [query, selectedSubjects, diff, popRange, rateRange, courses]);

  return (
    <div className="filter-wrapper">
      <div className="search-header">
        <input
          className="search-input"
          placeholder="Search courses..."
          value={query}
          onChange={(e) => setQuery(e.target.value)}
        />
        <button className={`btn-filter-toggle ${isOpen ? 'active' : ''}`} onClick={() => setIsOpen(!isOpen)}>
          {isOpen ? "✕ Close Filters" : "Filter"}
        </button>
      </div>

      {isOpen && (
        <div className="filter-panel">
          {/* Subjects Tag Cloud */}
          <div className="filter-section">
            <label>Subject Filter</label>
            <div className="tag-cloud">
              {allSubjects.map(s => (
                <button
                  key={s.subject}
                  className={`filter-tag ${selectedSubjects.includes(s.subject) ? 'active' : ''}`}
                  onClick={() => toggleSubject(s.subject)}
                >
                  {s.subject}
                </button>
              ))}
            </div>
          </div>

          <div className="filter-grid">
            {/* Difficulty */}
            <div className="filter-group">
              <label>Difficulty</label>
              <select value={diff} onChange={(e) => setDiff(e.target.value)}>
                <option value="All">All</option>
                <option value="EASY">Easy</option>
                <option value="MEDIUM">Medium</option>
                <option value="HARD">Hard</option>
              </select>
            </div>

            {/* Popularity Range */}
            <div className="filter-group">
              <label>Popularity</label>
              <div className="range-inputs">
                <input type="number" placeholder="0" value={popRange.min} onChange={(e) => setPopRange({...popRange, min: e.target.value})}/>
                <span>-</span>
                <input type="number" placeholder="999..." value={popRange.max} onChange={(e) => setPopRange({...popRange, max: e.target.value})}/>
              </div>
            </div>

            {/* Rating Range */}
            <div className="filter-group">
              <label>Rating</label>
              <div className="range-inputs">
                <input type="number" step="0.1" placeholder="0.0" value={rateRange.min} onChange={(e) => setRateRange({...rateRange, min: e.target.value})}/>
                <span>-</span>
                <input type="number" step="0.1" placeholder="5.0" value={rateRange.max} onChange={(e) => setRateRange({...rateRange, max: e.target.value})}/>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default CourseFilters;