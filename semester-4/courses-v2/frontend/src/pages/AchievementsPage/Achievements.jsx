import "./Achievements.css";
import IconPreview from "./IconPreview";
import { useNavigate } from "react-router-dom";

export default function Achievements() {
  const navigate = useNavigate();

  return (
    <div className="achievements">
      <div className="achievements-header">
        <h1>Moje osiągnięcia</h1>

        <p>
          Zdobywaj osiągnięcia podczas nauki i rozwijania swoich umiejętności.
        </p>
      </div>

      <div className="achievements-actions">
        <button
          className="profile-back-btn"
          onClick={() => navigate("/user-page")}
        >
          Wróć
        </button>
      </div>

      <IconPreview />
    </div>
  );
}