# pick advice text for a predicted class name
from agrivision.data.recommendations import DISEASE_KEYWORDS, PEST_KEYWORDS, RECOMMENDATIONS


def is_healthy_prediction(pred_class, advice):
    # for healthy  hide confidence on the page
    if advice.get("category", "").lower() == "healthy":
        return True
    return "healthy" in pred_class.lower()


def get_pesticide_heading(category):
    cat = (category or "").lower()
    if "healthy" in cat:
        return "Pesticide"
    if "pest" in cat:
        return "Suggested insecticide"
    if "disease" in cat or "virus" in cat:
        return "Suggested fungicide / spray"
    return "Suggested pesticide"


def get_advice(label):
    # 1) exact key
    if label in RECOMMENDATIONS:
        return RECOMMENDATIONS[label]

    # 2) fuzzy-ish contains match
    label_lower = label.lower()
    keys = sorted(RECOMMENDATIONS.keys(), key=len, reverse=True)
    for key in keys:
        k = key.lower()
        if k == label_lower or k in label_lower:
            return RECOMMENDATIONS[key]

    if "healthy" in label_lower:
        return RECOMMENDATIONS["healthy"]

    # 3) last resort based on keywords
    if any(k in label_lower for k in PEST_KEYWORDS):
        category = "pest"
        pesticide = "Imidacloprid / Lambda-cyhalothrin (read packet first)"
    elif any(k in label_lower for k in DISEASE_KEYWORDS):
        category = "disease"
        pesticide = "Mancozeb / Copper oxychloride (read packet first)"
    else:
        category = "unknown"
        pesticide = "Ask local agri officer"

    return {
        "category": category,
        "pesticide": pesticide,
        "treatments": [
            "follow local guidelines",
            "monitor first, spray only if needed",
        ],
        "care_steps": [
            "remove badly infected leaves",
            "dont overwater",
            "check field once a week",
        ],
    }
