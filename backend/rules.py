"""Keyword-based analysis, used when there is no API key or the AI call fails."""
import re

from schemas import Brief, Item

# topic -> (keywords, question to ask if the topic is absent)
TOPICS = {
    "Target users": (r"users?|customers?|students?|clients?|audience|admins?|staff",
                     "Who will use this, and what is their main goal?"),
    "Features": (r"features?|login|sign ?up|dashboard|payments?|search|chat|upload|booking|reports?",
                 "Which features are must-have for the first version?"),
    "Platform": (r"website|web|mobile|android|ios|app|desktop",
                 "Should this be a website, a mobile app, or both?"),
    "Timeline": (r"deadline|days?|weeks?|months?|tomorrow|launch|by \d+",
                 "When do you need the first version?"),
    "Budget": (r"budget|cost|price|rs\.?|inr|₹|\$",
               "What is your budget range?"),
}
NEGATION = r"\b(?:no|not|without|don['’]t|do not)\b"
CATEGORIES = {"Features": "feature", "Platform": "deliverable",
              "Timeline": "date", "Budget": "constraint"}
VAGUE = r"nice|good|modern|simple|easy|fast|soon|etc|some|better|cool|user[- ]friendly|asap|quickly|clean|professional|urgent"


def _sentences(text: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?।])\s+|\n+", text) if s.strip()]


def analyse_with_rules(text: str) -> Brief:
    brief = Brief()
    sentences = _sentences(text)

    for topic, (pattern, question) in TOPICS.items():
        regex = re.compile(rf"(?<!\w)(?:{pattern})(?!\w)", re.IGNORECASE)
        match = next((s for s in sentences if regex.search(s)), None)
        if match:
            negated = re.search(NEGATION, match, re.IGNORECASE)
            (brief.unclear if negated else brief.confirmed).append(Item(
                title=topic, detail=match, quote=match, category=CATEGORIES.get(topic, "other")))
        else:
            brief.missing.append(Item(title=topic, detail=f"{topic} is not mentioned."))
            brief.questions.append(question)

    vague = re.compile(rf"\b(?:{VAGUE})\b", re.IGNORECASE)
    for sentence in sentences:
        words = sorted({w.lower() for w in vague.findall(sentence)})
        if words:
            listed = ", ".join(words)
            brief.unclear.append(Item(title="Vague wording",
                                      detail=f"'{listed}' needs a measurable meaning.",
                                      quote=sentence))
            brief.questions.append(f"What exactly do you mean by '{listed}'?")
    return brief
