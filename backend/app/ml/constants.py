TOP_COUNTRIES: tuple[str, ...] = (
    "Other",
    "India",
    "USA",
    "Canada",
    "Australia",
    "UK",
    "Germany",
    "Mexico",
    "Turkey",
    "France",
)

COUNTRIES: tuple[str, ...] = (
    "Afghanistan", "Albania", "Andorra", "Argentina", "Armenia", "Australia",
    "Austria", "Azerbaijan", "Bahamas", "Bahrain", "Bangladesh", "Belarus",
    "Belgium", "Bhutan", "Bolivia", "Bosnia", "Brazil", "Bulgaria", "Canada",
    "Chile", "China", "Colombia", "Costa Rica", "Croatia", "Cyprus",
    "Czech Republic", "Denmark", "Ecuador", "Egypt", "Estonia", "Finland",
    "France", "Georgia", "Germany", "Ghana", "Greece", "Hong Kong", "Hungary",
    "Iceland", "India", "Indonesia", "Iraq", "Ireland", "Israel", "Italy",
    "Jamaica", "Japan", "Jordan", "Kazakhstan", "Kenya", "Kosovo", "Kuwait",
    "Kyrgyzstan", "Latvia", "Lebanon", "Liechtenstein", "Lithuania",
    "Luxembourg", "Malaysia", "Maldives", "Malta", "Mexico", "Moldova",
    "Monaco", "Montenegro", "Morocco", "Nepal", "Netherlands", "New Zealand",
    "Nigeria", "North Macedonia", "Norway", "Oman", "Other", "Pakistan",
    "Panama", "Paraguay", "Peru", "Philippines", "Poland", "Portugal", "Qatar",
    "Romania", "Russia", "San Marino", "Serbia", "Singapore", "Slovakia",
    "Slovenia", "South Africa", "South Korea", "Spain", "Sri Lanka", "Sweden",
    "Switzerland", "Syria", "Taiwan", "Tajikistan", "Thailand", "Trinidad",
    "Turkey", "UAE", "UK", "USA", "Ukraine", "Uruguay", "Uzbekistan",
    "Vatican City", "Venezuela", "Vietnam", "Yemen",
)

GENDERS: tuple[str, ...] = ("Female", "Male")

ACADEMIC_LEVELS: tuple[str, ...] = (
    "High School",
    "Undergraduate",
    "Graduate",
)

PLATFORMS: tuple[str, ...] = (
    "Facebook",
    "Instagram",
    "KakaoTalk",
    "LINE",
    "LinkedIn",
    "Snapchat",
    "TikTok",
    "Twitter",
    "VKontakte",
    "WeChat",
    "WhatsApp",
    "YouTube",
)

PURPOSES: tuple[str, ...] = (
    "Education",
    "Entertainment",
    "Networking",
    "News",
)

STRESS_LEVELS: tuple[str, ...] = (
    "Low",
    "Medium",
    "High",
    "Very High",
)

FEATURE_COLUMNS: tuple[str, ...] = (
    "Study_Hours",
    "Age",
    "Avg_Daily_Usage_Hours",
    "Daily_Unlocks",
    "Physical_Activity_Hours",
    "Sleep_Hours_Per_Night",
    "Gender",
    "Country",
    "Academic_Level",
    "Most_Used_Platform",
    "Purpose_Of_Use",
    "Grouped_country",
    "Stress_Level",
)

MODEL_METADATA: dict[str, object] = {
    "algorithm": "Random Forest Regressor",
    "r2_score": 0.9177,
    "mae": 0.2761,
    "rmse": 0.3833,
    "training_samples": 4998,
    "score_scale": {"min": 1.0, "max": 10.0},
    "dataset_score_range": {"min": 3.6, "max": 9.4, "mean": 6.23},
}


def group_country(country: str) -> str:
    return country if country in TOP_COUNTRIES else "Other"
