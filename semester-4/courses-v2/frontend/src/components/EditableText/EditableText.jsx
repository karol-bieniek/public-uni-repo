import React, { useState, useEffect } from "react";
import "./editableText.css";

export default function EditableText({ value, onSave, label, isTextArea = false }) {
  const [isEditing, setIsEditing] = useState(false);
  const [tempValue, setTempValue] = useState(value);

  // Keep temp value in sync if the prop changes externally
  useEffect(() => {
    setTempValue(value);
  }, [value]);

  const handleSave = () => {
    onSave(tempValue);
    setIsEditing(false);
  };

  const handleCancel = () => {
    setTempValue(value);
    setIsEditing(false);
  };

  if (isEditing) {
    return (
      <div className="inline-edit-wrapper">
        {isTextArea ? (
          <textarea 
            className="edit-input-field"
            value={tempValue} 
            onChange={(e) => setTempValue(e.target.value)}
            autoFocus
          />
        ) : (
          <input 
            className="edit-input-field"
            type="text" 
            value={tempValue} 
            onChange={(e) => setTempValue(e.target.value)}
            autoFocus
          />
        )}
        <div className="edit-controls">
          <button onClick={handleSave} className="btn-confirm-blue">Save</button>
          <button onClick={handleCancel} className="btn-ghost">✕</button>
        </div>
      </div>
    );
  }

  return (
    <div className="editable-display" onClick={() => setIsEditing(true)}>
      <span>{value || `Click to add ${label}...`}</span>
      <i className="edit-icon">✎</i>
    </div>
  );
}