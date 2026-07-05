import json
import random
import shutil
from pathlib import Path

ROADS = ["ROAD_A", "ROAD_B", "ROAD_C", "ROAD_D"]

BASE_DIR = Path(__file__).resolve().parent.parent
SOURCE_IMAGE_DIR = BASE_DIR / "static" / "road_images"
SNAPSHOT_DIR = BASE_DIR / "generated_snapshots"
METADATA_FILE = SOURCE_IMAGE_DIR / "metadata.json"

SNAPSHOT_METADATA: dict[str, dict[str, int | str]] = {}


def _load_metadata() -> dict:
    if not METADATA_FILE.exists():
        raise FileNotFoundError(f"Metadata file not found: {METADATA_FILE}")

    with open(METADATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def _density_for_road(road_id: str) -> str:
    weights = {
        "ROAD_A": [0.25, 0.45, 0.30],
        "ROAD_B": [0.30, 0.35, 0.35],
        "ROAD_C": [0.40, 0.40, 0.20],
        "ROAD_D": [0.20, 0.45, 0.35],
    }

    return random.choices(
        ["LOW", "MEDIUM", "HIGH"],
        weights=weights.get(road_id, [1, 1, 1])
    )[0]


def generate_snapshot(
    road_id: str,
    density: str | None = None
) -> dict[str, int | str]:
    road_id = road_id.upper()
    density = (density or _density_for_road(road_id)).upper()

    metadata = _load_metadata()

    if density not in metadata:
        raise ValueError(f"Invalid density: {density}")

    selected_item = random.choice(metadata[density])

    image_name = selected_item["image"]
    source_path = SOURCE_IMAGE_DIR / density / image_name

    if not source_path.exists():
        raise FileNotFoundError(f"Image not found: {source_path}")

    SNAPSHOT_DIR.mkdir(parents=True, exist_ok=True)

    output_path = SNAPSHOT_DIR / f"{road_id}.jpg"
    shutil.copy(source_path, output_path)

    result = {
        "road_id": road_id,
        "image_path": str(output_path),
        "density": density,
        "expected_vehicle_count": int(selected_item["vehicle_count"]),
        "expected_queue_length": int(selected_item["queue_length"]),
    }

    SNAPSHOT_METADATA[road_id] = result
    return result


def generate_all_snapshots(
    skip_roads: set[str] | None = None
) -> list[dict[str, int | str]]:
    skip_roads = {road.upper() for road in (skip_roads or set())}

    results = []

    for road_id in ROADS:
        if road_id in skip_roads and road_id in SNAPSHOT_METADATA:
            results.append(SNAPSHOT_METADATA[road_id])
            continue

        results.append(generate_snapshot(road_id))

    return results


def get_snapshot_path(road_id: str) -> str:
    return str(SNAPSHOT_DIR / f"{road_id.upper()}.jpg")


def get_snapshot_metadata(road_id: str) -> dict[str, int | str] | None:
    return SNAPSHOT_METADATA.get(road_id.upper())


def simulate_cleared_road(road_id: str) -> dict[str, int | str]:
    return generate_snapshot(road_id.upper(), density="LOW")
# import random
# from pathlib import Path
# import cv2
# import numpy as np

# ROADS = ["ROAD_A", "ROAD_B", "ROAD_C", "ROAD_D"]
# SNAPSHOT_DIR = Path(__file__).resolve().parent.parent / "generated_snapshots"
# SNAPSHOT_METADATA: dict[str, dict[str, int | str]] = {}

# DENSITY_RANGES = {
#     "LOW": (6, 14),
#     "MEDIUM": (18, 34),
#     "HIGH": (38, 65),
# }
# def _density_for_road(road_id: str) -> str:
#     weights = {
#         "ROAD_A": [0.25, 0.45, 0.30],
#         "ROAD_B": [0.30, 0.35, 0.35],
#         "ROAD_C": [0.40, 0.40, 0.20],
#         "ROAD_D": [0.20, 0.45, 0.35],
#     }
#     return random.choices(["LOW", "MEDIUM", "HIGH"], weights=weights.get(road_id, [1, 1, 1]))[0]


# def _draw_road_base(width: int, height: int, road_id: str, density: str) -> np.ndarray:
#     image = np.full((height, width, 3), (52, 52, 52), dtype=np.uint8)
#     cv2.rectangle(image, (0, 0), (width, 80), (34, 34, 34), -1)
#     cv2.putText(image, road_id, (25, 48), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (240, 240, 240), 2)
#     cv2.putText(image, density, (width - 150, 48), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (80, 220, 255), 2)

#     lane_x = [width // 4, width // 2, (width * 3) // 4]
#     for x in lane_x:
#         for y in range(95, height, 70):
#             cv2.line(image, (x, y), (x, min(y + 35, height)), (220, 220, 220), 2)
#     return image


# def generate_snapshot(road_id: str, density: str | None = None) -> dict[str, int | str]:
#     road_id = road_id.upper()
#     density = density or _density_for_road(road_id)
#     min_count, max_count = DENSITY_RANGES[density]
#     vehicle_count = random.randint(min_count, max_count)
#     width, height = 960, 540
#     image = _draw_road_base(width, height, road_id, density)

#     colors = [(48, 141, 255), (80, 210, 120), (225, 90, 90), (215, 195, 70), (190, 95, 225)]
#     lane_centers = [185, 345, 515, 675, 815]
#     for i in range(vehicle_count):
#         lane_x = random.choice(lane_centers) + random.randint(-18, 18)
#         y = random.randint(115, height - 50)
#         vehicle_w = random.randint(36, 58)
#         vehicle_h = random.randint(22, 40)
#         color = random.choice(colors)
#         cv2.rectangle(
#             image,
#             (max(0, lane_x - vehicle_w // 2), y),
#             (min(width - 1, lane_x + vehicle_w // 2), min(height - 1, y + vehicle_h)),
#             color,
#             -1,
#         )
#         cv2.rectangle(
#             image,
#             (max(0, lane_x - vehicle_w // 2), y),
#             (min(width - 1, lane_x + vehicle_w // 2), min(height - 1, y + vehicle_h)),
#             (15, 15, 15),
#             1,
#         )

#     queue_threshold = int(height * 0.40)
#     expected_queue_length = int(vehicle_count * random.uniform(0.45, 0.80))
#     cv2.line(image, (0, queue_threshold), (width, queue_threshold), (90, 90, 90), 1)

#     SNAPSHOT_DIR.mkdir(parents=True, exist_ok=True)
#     image_path = SNAPSHOT_DIR / f"{road_id}.jpg"
#     cv2.imwrite(str(image_path), image)

#     metadata = {
#         "road_id": road_id,
#         "image_path": str(image_path),
#         "expected_vehicle_count": vehicle_count,
#         "expected_queue_length": expected_queue_length,
#     }
#     SNAPSHOT_METADATA[road_id] = metadata
#     return metadata


# def generate_all_snapshots(skip_roads: set[str] | None = None) -> list[dict[str, int | str]]:
#     skip_roads = {road.upper() for road in (skip_roads or set())}
#     results = []
#     for road_id in ROADS:
#         if road_id in skip_roads and road_id in SNAPSHOT_METADATA:
#             results.append(SNAPSHOT_METADATA[road_id])
#             continue
#         results.append(generate_snapshot(road_id))
#     return results
#   # Free serverless AI models


# def get_snapshot_path(road_id: str) -> str:
#     return str(SNAPSHOT_DIR / f"{road_id.upper()}.jpg")


# def get_snapshot_metadata(road_id: str) -> dict[str, int | str] | None:
#     return SNAPSHOT_METADATA.get(road_id.upper())


# def simulate_cleared_road(road_id: str) -> dict[str, int | str]:
#     return generate_snapshot(road_id.upper(), density="LOW")

# result=generate_snapshot("ROAD_A")
# print(result)