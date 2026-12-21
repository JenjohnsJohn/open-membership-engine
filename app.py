def active(day, start, end, pauses):
    if start >= end or any(a >= b for a,b in pauses):
        raise ValueError("invalid date range")
    return start <= day < end and not any(a <= day < b for a,b in pauses)
