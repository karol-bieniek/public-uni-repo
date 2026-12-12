import { useEffect, useState, useCallback, useRef } from "react";
import { API_BASE_URL } from "../../config.js";
import "./chat.css";

export default function Chat() {
    const API_BASE = `${API_BASE_URL}/chat`;
    
    const loggedUser = JSON.parse(localStorage.getItem("user"));
    const loggedId = loggedUser?.id;

    const [activeChats, setActiveChats] = useState([]);
    const [allUsers, setAllUsers] = useState([]);
    const [showUserList, setShowUserList] = useState(false);
    const [selectedUser, setSelectedUser] = useState(null); 
    const [messages, setMessages] = useState([]); 
    const [newMessage, setNewMessage] = useState(""); 
    
    const messagesEndRef = useRef(null);

    const loadActiveChats = useCallback(async () => {
        if (!loggedId) return;
        try {
            const res = await fetch(`${API_BASE}/active/${loggedId}`);
            if (res.ok) setActiveChats(await res.json());
        } catch (error) {
            console.error("Błąd ładowania listy czatów:", error);
        }
    }, [loggedId]);

    const loadAllUsers = useCallback(async () => {
        if (!loggedId) return;
        try {
            const res = await fetch(`${API_BASE}/users/${loggedId}`);
            if (res.ok) setAllUsers(await res.json());
        } catch (error) {
            console.error("Błąd ładowania użytkowników:", error);
        }
    }, [loggedId]);

    const loadChatHistory = useCallback(async (chatWithId) => {
        if (!loggedId || !chatWithId) return;
        try {
            const res = await fetch(`${API_BASE}/history?logged_id=${loggedId}&chat_with_id=${chatWithId}`);
            if (res.ok) setMessages(await res.json());
        } catch (error) {
            console.error("Błąd ładowania historii czatu:", error);
        }
    }, [loggedId]);

    const scrollToBottom = () => {
        messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
    };

    useEffect(() => {
        loadActiveChats();
        loadAllUsers();
    }, [loadActiveChats, loadAllUsers]);

    useEffect(() => {
        if (!selectedUser) return;
        loadChatHistory(selectedUser.id);
        
        const interval = setInterval(() => {
            loadChatHistory(selectedUser.id);
        }, 3000);

        return () => clearInterval(interval);
    }, [selectedUser, loadChatHistory]);

    useEffect(() => {
        scrollToBottom();
    }, [messages]);


    const handleSelectNewUser = (user) => {
        setSelectedUser(user);
        setShowUserList(false);
        
        if (!activeChats.some(c => c.id === user.id)) {
            setActiveChats(prev => [user, ...prev]);
        }
    };

    const handleSendMessage = async (e) => {
        e.preventDefault();
        if (!newMessage.trim() || !selectedUser) return;

        try {
            const res = await fetch(`${API_BASE}/send`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    sender_id: loggedId,
                    receiver_id: selectedUser.id,
                    message: newMessage
                })
            });

            if (res.ok) {
                setNewMessage("");
                loadChatHistory(selectedUser.id);
                loadActiveChats();
            }
        } catch (error) {
            console.error("Błąd wysyłania wiadomości:", error);
        }
    };

    return (
        <div className="chat-container">
            <div className="chat-sidebar">
                <div className="sidebar-header">
                    <h3>Konwersacje</h3>
                    <button 
                        className="btn-new-chat"
                        onClick={() => setShowUserList(!showUserList)}
                    >
                        {showUserList ? "✖ Zamknij" : "➕ Nowy czat"}
                    </button>
                </div>

                {showUserList ? (
                    <div className="all-users-dropdown">
                        <h4>Wybierz użytkownika:</h4>
                        {allUsers.length === 0 ? (
                            <p className="empty-text">Brak innych użytkowników</p>
                        ) : (
                            allUsers.map(user => (
                                <div 
                                    key={user.id} 
                                    className="sidebar-user-item new-user-item"
                                    onClick={() => handleSelectNewUser(user)}
                                >
                                    <span className="user-icon">👤</span>
                                    <span className="user-name">{user.username}</span>
                                </div>
                            ))
                        )}
                    </div>
                ) : (
                    <div className="active-users-list">
                        {activeChats.length === 0 ? (
                            <p className="empty-chat-text">Brak aktywnych czatów. Kliknij "Nowy czat" powyżej!</p>
                        ) : (
                            activeChats.map(user => (
                                <div 
                                    key={user.id} 
                                    className={`sidebar-user-item ${selectedUser?.id === user.id ? "active" : ""}`}
                                    onClick={() => setSelectedUser(user)}
                                >
                                    <span className="user-icon">👤</span>
                                    <span className="user-name">{user.username}</span>
                                </div>
                            ))
                        )}
                    </div>
                )}
            </div>

            <div className="chat-main-window">
                {selectedUser ? (
                    <>
                        <div className="chat-window-header">
                            <h2>Rozmowa z: {selectedUser.username}</h2>
                        </div>

                        <div className="chat-messages-display">
                            {messages.length === 0 ? (
                                <p className="no-messages-yet">Brak wiadomości. Napisz coś, aby rozpocząć konwersację!</p>
                            ) : (
                                messages.map(msg => {
                                    const isMe = msg.sender_id === loggedId;
                                    
                                    const formatTime = (dateString) => {
                                        if (!dateString) return "";
                                        const date = new Date(dateString);
                                        return date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
                                    };

                                    return (
                                        <div 
                                            key={msg.id} 
                                            className={`message-row ${isMe ? "message-me" : "message-them"}`}
                                        >
                                            <div className="message-container-block">
                                                <div className="message-info">
                                                    <span className="message-author">
                                                        {isMe ? `${loggedUser?.username || "Ja"}: ` : msg.sender_name ? `${msg.sender_name}: ` : "Użytkownik: "}
                                                    </span>
                                                    <span className="message-time">{formatTime(msg.created_at)}</span>
                                                </div>
                                                
                                                <div className="message-bubble">
                                                    <p className="message-text">{msg.message}</p>
                                                </div>
                                            </div>
                                        </div>
                                    );
                                })
                            )}
                            <div ref={messagesEndRef} />
                        </div>
                        <form className="chat-input-area" onSubmit={handleSendMessage}>
                            <input
                                type="text"
                                value={newMessage}
                                onChange={(e) => setNewMessage(e.target.value)}
                                placeholder="Napisz wiadomość..."
                            />
                            <button type="submit" className="btn-primary">Wyślij</button>
                        </form>
                    </>
                ) : (
                    <div className="no-chat-selected">
                        <p>Wybierz użytkownika z panelu bocznego lub rozpocznij nowy czat, aby rozmawiać.</p>
                    </div>
                )}
            </div>
        </div>
    );
}