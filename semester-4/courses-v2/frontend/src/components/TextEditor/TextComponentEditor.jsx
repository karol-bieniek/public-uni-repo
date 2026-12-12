import React, { useState, useEffect } from "react";
import ReactMarkdown from 'react-markdown';

import "./textEditor.css"

export default function TextComponentEditor({ content, onSave }) {
  const [isEditing, setIsEditing] = useState(false);
  const [tempText, setTempText] = useState(content || "");

  const handleSave = () => {
    onSave(tempText);
    setIsEditing(false);
  };

  if (isEditing) {
    return (
      <div className="md-editor-container">
        <textarea
          autoFocus
          className="md-textarea"
          value={tempText}
          onChange={(e) => setTempText(e.target.value)}
          placeholder="Type Markdown here (e.g. # Header)..."
        />
        <div className="flex gap-2 mt-2">
          <button onClick={handleSave} className="btn-confirm-blue">Save Content</button>
          <button onClick={() => setIsEditing(false)} className="btn-ghost">Cancel</button>
        </div>
      </div>
    );
  }

  return (
    <div className="md-preview-wrapper" onClick={() => setIsEditing(true)}>
      <div className="md-preview-content">
        {content ? (
          <ReactMarkdown>{content}</ReactMarkdown>
        ) : (
          <span className="text-gray-400 italic">Click to add Markdown content...</span>
        )}
      </div>
      <div className="edit-overlay-hint">Click to Edit</div>
    </div>
  );
}