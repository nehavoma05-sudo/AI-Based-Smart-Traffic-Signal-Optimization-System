import os
import random
from functools import lru_cache

import cv2

from app.services.snapshot_generator import get_snapshot_metadata

VEHICLE_CLASS_IDS = {2, 3, 5, 7}


@lru_cache(maxsize=1)
def get_yolo_model():
    from ultralytics import YOLO

    model_path = os.getenv("YOLO_MODEL_PATH", "yolov8s.pt")
    return YOLO(model_path)


def _fallback_counts(road_id: str) -> tuple[int, int]:
    metadata = get_snapshot_metadata(road_id)
    if metadata:
        return int(metadata["expected_vehicle_count"]), int(metadata["expected_queue_length"])
    return random.randint(8, 36), random.randint(5, 28)


# def analyze_snapshot(image_path: str, road_id: str) -> dict:
#     road_id = road_id.upper()
#     vehicle_count = 0
#     queue_length = 0
#     image = cv2.imread(image_path)

#     if image is not None:
#         height = image.shape[0]
#         queue_zone_start = height * 0.40
#         try:
#             model = get_yolo_model()
#             results = model(image_path, verbose=False)
#             for result in results:
#                 for box in result.boxes:
#                     class_id = int(box.cls[0])
#                     if class_id not in VEHICLE_CLASS_IDS:
#                         continue
#                     vehicle_count += 1
#                     x1, y1, x2, y2 = box.xyxy[0].tolist()
#                     center_y = (y1 + y2) / 2
#                     if center_y >= queue_zone_start:
#                         queue_length += 1
#         except Exception:
#             vehicle_count, queue_length = _fallback_counts(road_id)

#     if vehicle_count < 2:
#         fallback_vehicle_count, fallback_queue_length = _fallback_counts(road_id)
#         vehicle_count = max(vehicle_count, fallback_vehicle_count)
#         queue_length = max(queue_length, fallback_queue_length)

#     accident_flag = random.random() < 0.05
#     emergency_vehicle = random.random() < 0.03

#     return {
#         "road_id": road_id,
#         "image_path": image_path,
#         "vehicle_count": int(vehicle_count),
#         "queue_length": int(queue_length),
#         "waiting_time": round(queue_length * 2.5, 2),
#         "accident_flag": accident_flag,
#         "emergency_vehicle": emergency_vehicle,
#     }

def analyze_snapshot(image_path: str, road_id: str) -> dict:
    road_id = road_id.upper()

    metadata_vehicle_count, metadata_queue_length = _fallback_counts(road_id)

    yolo_vehicle_count = 0
    yolo_queue_length = 0

    image = cv2.imread(image_path)

    if image is not None:
        height = image.shape[0]

        # Bottom 60% is treated as queue zone
        queue_zone_start = height * 0.40

        try:
            model = get_yolo_model()
            results = model(image_path, verbose=False, conf=0.15)

            for result in results:
                for box in result.boxes:
                    class_id = int(box.cls[0])

                    if class_id not in VEHICLE_CLASS_IDS:
                        continue

                    yolo_vehicle_count += 1

                    x1, y1, x2, y2 = box.xyxy[0].tolist()
                    center_y = (y1 + y2) / 2

                    if center_y >= queue_zone_start:
                        yolo_queue_length += 1

        except Exception:
            pass

    # YOLO is only used if it gives reasonable values.
    # Otherwise metadata is more reliable for generated images.
    if yolo_vehicle_count >= metadata_vehicle_count * 0.50:
        vehicle_count = yolo_vehicle_count
    else:
        vehicle_count = metadata_vehicle_count

    if yolo_queue_length >= metadata_queue_length * 0.50:
        queue_length = yolo_queue_length
    else:
        queue_length = metadata_queue_length

    accident_flag = random.random() < 0.05
    emergency_vehicle = random.random() < 0.03

    return {
        "road_id": road_id,
        "image_path": image_path,
        "vehicle_count": int(vehicle_count),
        "queue_length": int(queue_length),
        "waiting_time": round(queue_length * 2.5, 2),
        "accident_flag": accident_flag,
        "emergency_vehicle": emergency_vehicle,
    }