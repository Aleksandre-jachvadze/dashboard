def calculate_summary_from_rows(rows):
    """
    rows: list of tuples (date, steps, heart_rate, sleep_hours)
    returns dict with summary or None
    """
    if not rows:
        return None
    count = len(rows)
    total_steps = sum((r[1] or 0) for r in rows)
    avg_hr = sum((r[2] or 0) for r in rows) / count
    avg_sleep = sum((r[3] or 0) for r in rows) / count
    min_hr = min((r[2] for r in rows))
    max_hr = max((r[2] for r in rows))
    return {
        'count': count,
        'total_steps': total_steps,
        'avg_heart_rate': round(avg_hr,1),
        'avg_sleep_hours': round(avg_sleep,1),
        'min_heart_rate': min_hr,
        'max_heart_rate': max_hr
    }
