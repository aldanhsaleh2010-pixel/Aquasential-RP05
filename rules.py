# Aquasential - Safety Simulation Rules

DANGER_DISTANCE = 300
SAFE_DELAY = 3


def detect_risk(distance_cm, adult_present):
    if distance_cm < 0:
        raise ValueError("Distance cannot be negative")

    return distance_cm <= DANGER_DISTANCE and not adult_present

def generate_alert(danger):
    return danger


def control_barrier(danger, barrier_raised, safe_seconds):
    if safe_seconds < 0:
        raise ValueError("Safe time cannot be negative")

    if danger:
        return True

    if safe_seconds >= SAFE_DELAY:
        return False

    return barrier_raised


def evaluate_system(distance_cm, adult_present,
                    barrier_raised=False, safe_seconds=0):

    danger = detect_risk(distance_cm, adult_present)
    alert = generate_alert(danger)
    barrier = control_barrier(
        danger, barrier_raised, safe_seconds
    )

    return {
        "danger": danger,
        "alert": alert,
        "barrier_raised": barrier
    }
