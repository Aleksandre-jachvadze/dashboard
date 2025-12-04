# rules for alerts: editable
HR_LOW = 50
HR_HIGH = 100
SLEEP_MIN = 5
STEPS_MIN = 3000

def generate_alerts_from_record(record):
    """
    record: (date, steps, heart_rate, sleep_hours)
    returns: list of messages
    """
    messages = []
    if not record:
        return messages
    date, steps, hr, sleep = record[0], record[1], record[2], record[3]
    try:
        if hr is not None and (hr < HR_LOW or hr > HR_HIGH):
            messages.append(f"Abnormal heart rate: {hr} bpm")
        if sleep is not None and sleep < SLEEP_MIN:
            messages.append(f"Low sleep hours: {sleep} h")
        if steps is not None and steps < STEPS_MIN:
            messages.append(f"Low steps today: {steps}")
    except Exception:
        pass
    return messages
