import { useEffect, useState } from "react";
import { API_BASE_URL } from "../../config.js";

import {
  FaTrophy,
  FaGraduationCap,
  FaBook,
  FaBullseye,
  FaArrowUp,
  FaStar,
  FaCrown,
  FaComments,
  FaLightbulb
} from "react-icons/fa";

export default function IconPreview() {
  const [userAchievements, setUserAchievements] = useState([]);
  const [allAchievements, setAllAchievements] = useState([]);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const user = JSON.parse(localStorage.getItem("user"));
        const userId = user?.id;

        const [userRes, allRes] = await Promise.all([
          fetch(`${API_BASE_URL}/achievements/${userId}`),
          fetch(`${API_BASE_URL}/achievements`)
        ]);

        const userData = await userRes.json();
        const allData = await allRes.json();

        if (userRes.ok) {
          setUserAchievements(userData);
        }

        if (allRes.ok) {
          setAllAchievements(allData);
        }
      } catch (e) {
        console.error(e);
      }
    };

    fetchData();
  }, []);

  const achievements = [
    {
      id: 1,
      Icon: FaStar,
      color: "#3b82f6",
      title: "Pierwsze logowanie",
      description: "Przyznawane po pierwszym zalogowaniu do platformy."
    },
    {
      id: 2,
      Icon: FaBook,
      color: "#00d4ff",
      title: "Pierwszy kurs rozpoczęty",
      description: "Rozpocznij swój pierwszy kurs."
    },
    {
      id: 3,
      Icon: FaGraduationCap,
      color: "#22c55e",
      title: "Pierwsza lekcja ukończona",
      description: "Ukończ pierwszą lekcję w dowolnym kursie."
    },
    {
      id: 4,
      Icon: FaBullseye,
      color: "#f59e0b",
      title: "Pierwszy quiz rozwiązany",
      description: "Rozwiąż pierwszy quiz."
    },
    {
      id: 5,
      Icon: FaTrophy,
      color: "#f59e0b",
      title: "Pierwszy kurs ukończony",
      description: "Ukończ swój pierwszy kurs."
    },
    {
      id: 6,
      Icon: FaTrophy,
      color: "#c0c0c0",
      title: "10 kursów ukończonych",
      description: "Ukończ 10 różnych kursów."
    },
    {
      id: 7,
      Icon: FaCrown,
      color: "#ffd700",
      title: "50 kursów ukończonych",
      description: "Ukończ 50 różnych kursów."
    },
    {
      id: 8,
      Icon: FaBullseye,
      color: "#cd7f32",
      title: "3 kursy ukończone na 100%",
      description: "Ukończ 3 kursy ze 100% postępem."
    },
    {
      id: 9,
      Icon: FaBullseye,
      color: "#c0c0c0",
      title: "10 kursów ukończonych na 100%",
      description: "Ukończ 10 kursów ze 100% postępem."
    },
    {
      id: 10,
      Icon: FaBullseye,
      color: "#ffd700",
      title: "25 kursów ukończonych na 100%",
      description: "Ukończ 25 kursów ze 100% postępem."
    },
    {
      id: 11,
      Icon: FaLightbulb,
      color: "#cd7f32",
      title: "3 kursy rozpoczęte",
      description: "Rozpocznij 3 kursy."
    },
    {
      id: 12,
      Icon: FaLightbulb,
      color: "#c0c0c0",
      title: "10 kursów rozpoczętych",
      description: "Rozpocznij 10 kursów."
    },
    {
      id: 13,
      Icon: FaLightbulb,
      color: "#ffd700",
      title: "25 kursów rozpoczętych",
      description: "Rozpocznij 25 kursów."
    },
    {
      id: 14,
      Icon: FaLightbulb,
      color: "#facc15",
      title: "10 różnych kursów rozpoczętych",
      description: "Rozpocznij 10 różnych kursów."
    },
    {
      id: 15,
      Icon: FaComments,
      color: "#cd7f32",
      title: "5 komentarzy",
      description: "Dodaj 5 komentarzy."
    },
    {
      id: 16,
      Icon: FaComments,
      color: "#c0c0c0",
      title: "20 komentarzy",
      description: "Dodaj 20 komentarzy."
    },
    {
      id: 17,
      Icon: FaComments,
      color: "#ffd700",
      title: "100 komentarzy",
      description: "Dodaj 100 komentarzy."
    },
    {
      id: 18,
      Icon: FaStar,
      color: "#cd7f32",
      title: "1000 EXP",
      description: "Zdobądź 1000 EXP."
    },
    {
      id: 19,
      Icon: FaStar,
      color: "#c0c0c0",
      title: "10000 EXP",
      description: "Zdobądź 10000 EXP."
    },
    {
      id: 20,
      Icon: FaStar,
      color: "#ffd700",
      title: "50000 EXP",
      description: "Zdobądź 50000 EXP."
    },
    {
      id: 21,
      Icon: FaArrowUp,
      color: "#cd7f32",
      title: "Poziom 5",
      description: "Osiągnij poziom 5."
    },
    {
      id: 22,
      Icon: FaArrowUp,
      color: "#c0c0c0",
      title: "Poziom 15",
      description: "Osiągnij poziom 15."
    },
    {
      id: 23,
      Icon: FaArrowUp,
      color: "#ffd700",
      title: "Poziom 30",
      description: "Osiągnij poziom 30."
    }
  ];

  return (
    <div className="achievement-grid">
      {achievements.map(({ id, Icon, color, title, description }) => {
        const userAchievement = userAchievements.find(
          (a) => a.achievement_id === id
        );

        const achievementData = allAchievements.find(
          (a) => a.id === id
        );

        const status = userAchievement?.status ?? "IN_PROGRESS";
        const metricVal = userAchievement?.metric_val ?? 0;
        const requiredVal = achievementData?.required_val ?? 1;

        const progress = Math.min(
          (metricVal / requiredVal) * 100,
          100
        );

        return (
          <div
            key={id}
            className={`achievement-card ${
              status === "UNLOCKED"
                ? "achievement-unlocked"
                : "achievement-in-progress"
            }`}
          >
            <div className="achievement-icon-wrapper">
              <Icon
                size={36}
                color={status === "UNLOCKED" ? color : "#9ca3af"}
              />
            </div>

            <div className="achievement-title">{title}</div>

            <div className="achievement-badge">
              <span className="achievement-tooltip-trigger">
                Osiągnięcie
                <div className="achievement-tooltip">
                  {description}
                </div>
              </span>
            </div>

            <div className="achievement-progress">
              <div
                className="achievement-progress-fill"
                style={{ width: `${progress}%` }}
              />
            </div>

            <div className="achievement-progress-text">
              {metricVal} / {requiredVal}
            </div>
          </div>
        );
      })}
    </div>
  );
}