import React, { useState, useEffect } from "react";
import { API_BASE_URL } from "../../config.js";

export default function PostComponent({ post, onReplyAdded, isReply = false }) {
    const [replyText, setReplyText] = useState("");
    const [showReplyForm, setShowReplyForm] = useState(false);
    const [replies, setReplies] = useState([]);
    const loadReplies = async () => {
        try {
            const res = await fetch(`${API_BASE_URL}/forum/posts/${post.id}/replies`);
            const data = await res.json();
            setReplies(data);
        } catch (error) {
            console.error("Błąd pobierania odpowiedzi:", error);
        }
    };

    useEffect(() => {
        loadReplies();
    }, [post.id]);

    const loggedUser = JSON.parse(
        localStorage.getItem("user")
    );


    const handleSendReply = async () => {
        if (!replyText.trim()) return;
        
        const accountId = loggedUser?.id;
        if (!accountId) {
            alert("Musisz być zalogowany, aby odpowiedzieć!");
            return;
        }

        await fetch(`${API_BASE_URL}/forum/reply`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                sender_id: accountId,
                parent_id: post.id,
                message: replyText
            })
        });

        setReplyText("");
        setShowReplyForm(false);
        
        loadReplies();
        if (onReplyAdded) onReplyAdded();
    };

    const formatDate = (dateString) => {
        const date = new Date(dateString);
        return date.toLocaleString('pl-PL', {
            day: '2-digit', month: 'long', year: 'numeric',
            hour: '2-digit', minute: '2-digit', hour12: false
        });
    };

    return (
    <div className={`post-container ${isReply ? 'is-reply' : ''}`}>
        <div className="post-header">
            <span className="post-author">{post.username}</span>
            <span className="post-date">{post.created_at ? formatDate(post.created_at) : ""}</span>
        </div>
        
        <p className="post-message">{post.message}</p>

        <div className="post-actions">
            <button className="btn-reply" onClick={() => setShowReplyForm(!showReplyForm)}>
                {showReplyForm ? "Anuluj" : "Odpowiedz"}
            </button>
        </div>

        {showReplyForm && (
            <div className="reply-form">
                <input 
                    value={replyText}
                    onChange={(e) => setReplyText(e.target.value)}
                    placeholder="Napisz odpowiedź..."
                />
                <button className="btn-primary" onClick={handleSendReply}>Wyślij</button>
            </div>
        )}

        {replies.length > 0 && (
            <div className="replies-wrapper">
                {replies.map(reply => (
                    <PostComponent 
                        key={reply.id} 
                        post={reply} 
                        onReplyAdded={loadReplies} 
                        isReply={true} 
                    />
                ))}
            </div>
        )}
    </div>
);
}