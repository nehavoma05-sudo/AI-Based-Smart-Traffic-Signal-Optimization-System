def calculate_congestion_score(
    vehicle_count: int,
    queue_length: int,
    accident_flag: bool = False,
    emergency_vehicle: bool = False,
) -> float:
    if emergency_vehicle:
        return 1.0

    normalized_vehicle_count = min(vehicle_count / 100, 1)
    normalized_queue_length = min(queue_length / 70, 1)
    score = 0.6 * normalized_vehicle_count + 0.4 * normalized_queue_length

    if accident_flag:
        score += 0.15

    return round(max(0.0, min(score, 1.0)), 4)


def calculate_green_time(congestion_score: float, emergency_vehicle: bool = False) -> int:
    if emergency_vehicle:
        return 60
    if congestion_score < 0.30:
        return 20
    if congestion_score < 0.60:
        return 35
    return 50
