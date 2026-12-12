import React, { useState, useEffect } from "react";
import { API_BASE_URL } from "../../config.js";
import "./imageDrop.css"

export default function ImageComponentEditor({ content, onSave }) {
  const [isEditing, setIsEditing] = useState(!content);
  const [tempUrl, setTempUrl] = useState(content || "");
  const [isDragging, setIsDragging] = useState(false);

const handleFile = async (file) => {
  if (!file) return;

  const formData = new FormData();
  formData.append("file", file);
  if (content) {
    formData.append("old_url", content);
  }
  try {
    const res = await fetch(`${API_BASE_URL}/upload-image`, {
      method: "POST",
      body: formData,
    });

    const data = await res.json();
    if (data.url) {
      setTempUrl(data.url);
    }
  } catch (err) {
    console.error("Upload failed:", err);
  }
};

  const onDrop = async (e) => {
    e.preventDefault();
    setIsDragging(false);
    await handleFile(e.dataTransfer.files[0]);
  };

  const handleSave = () => {
    onSave(tempUrl);
    setIsEditing(false);
  };

  if (isEditing) {
    return (
      <div className="image-editor-container">
        <div 
          className={`drop-zone ${isDragging ? "dragging" : ""}`}
          onDragOver={(e) => { e.preventDefault(); setIsDragging(true); }}
          onDragLeave={() => setIsDragging(false)}
          onDrop={onDrop}
        >
          {tempUrl ? (
            <img src={tempUrl} alt="Preview" className="img-edit-preview" />
          ) : (
            <div className="drop-zone-prompt">
              <span>Drag & Drop Image or</span>
              <label className="file-label">
                Browse Files
                <input 
                  type="file" 
                  hidden 
                  accept="image/*" 
                  onChange={(e) => handleFile(e.target.files[0])} 
                />
              </label>
            </div>
          )}
        </div>


        <div className="flex gap-2 mt-3">
          <button onClick={handleSave} className="btn-confirm-blue">Accept Image</button>
          <button onClick={() => setIsEditing(false)} className="btn-ghost">Cancel</button>
        </div>
      </div>
    );
  }

  return (
    <div className="image-preview-wrapper" onClick={() => setIsEditing(true)}>
      <img src={content} alt="Course Content" className="final-image-render" />
      <div className="edit-overlay-hint">Click to Change Image</div>
    </div>
  );
}