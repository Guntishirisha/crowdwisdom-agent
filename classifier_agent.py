def classify_niche(text: str) -> str:
    text = text.lower()

    if any(word in text for word in ["election", "politics", "president", "government", "vote"]):
        return "politics"

    if any(word in text for word in ["nba", "sports", "football", "cricket", "match"]):
        return "sports"

    if any(word in text for word in ["weather", "rain", "temperature", "storm", "climate"]):
        return "weather"

    if any(word in text for word in ["crypto", "bitcoin", "ethereum", "token", "blockchain"]):
        return "crypto"

    return "other"