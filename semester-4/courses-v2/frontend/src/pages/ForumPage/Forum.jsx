import { useEffect, useState, useCallback } from "react";
import {PostComponent} from "../../components"; 
import { API_BASE_URL } from "../../config.js";
import "./forum.css";

export default function Forum() {
    const API_BASE = API_BASE_URL;
    const [posts, setPosts] = useState([]);
    const [text, setText] = useState("");

    const loggedUser = JSON.parse(
    localStorage.getItem("user"));

    const loadPosts = useCallback(async () => {
        try {
            const res = await fetch(`${API_BASE}/forum/posts`);
            const data = await res.json();
            setPosts(data);
        } catch (error) {
            console.error("Błąd ładowania postów:", error);
        }
    }, [API_BASE]);

    useEffect(() => {
        loadPosts();
    }, [loadPosts]);

    const createPost = async () => {
        if (!text.trim()) return;

        await fetch(`${API_BASE}/forum/posts`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                sender_id: loggedUser?.id,
                message: text
            })
        });

        setText("");
        loadPosts();
    };

    return (
        <div className="forum-wrapper">
            <h1 className="forum-title">Forum dyskusyjne</h1>
            
            <div className="create-post-area">
                <input
                    value={text}
                    onChange={(e) => setText(e.target.value)}
                    placeholder="Napisz nowy post..."
                />
                <button className="btn-primary" onClick={createPost}>
                    Dodaj post
                </button>
            </div>

            <div className="posts-list">
                {posts.map(post => (
                    <PostComponent 
                        key={post.id} 
                        post={post} 
                        onReplyAdded={loadPosts}
                        loggedUser={loggedUser}
                    />
                ))}
            </div>
        </div>
    );
}