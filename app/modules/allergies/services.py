def check_allergy_conflict(medicine_name: str, active_ingredient: str, user_allergies: str):
    """Return the first allergy that matches the medicine, or None."""
    if not user_allergies:
        return None
    allergies_list = [a.strip().lower() for a in user_allergies.split(",") if a.strip()]
    haystack = f"{medicine_name} {active_ingredient}".lower()
    for allergy in allergies_list:
        if allergy in haystack:
            return allergy
    return None
