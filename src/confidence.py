def calculate_confidence(change_pct):

    abs_change = abs(change_pct)

    if abs_change >= 50:
        return 0.95

    elif abs_change >= 40:
        return 0.90

    elif abs_change >= 30:
        return 0.85

    elif abs_change >= 20:
        return 0.80

    elif abs_change >= 15:
        return 0.75

    elif abs_change >= 10:
        return 0.70

    return 0.0