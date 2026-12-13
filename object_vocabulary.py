
# Standard COCO classes supported by YOLO11
COCO_OBJECT_CLASSES = {
    "Bottle": 39,
    "Book": 73,
    "Backpack": 24,
    "Handbag": 26,
    "Suitcase": 28,
    "Cup": 41,
    "Scissors": 76,
    "Cell phone": 67,
    "Laptop": 63,
    "Keyboard": 66,
    "Remote": 65,
    "Mouse": 64,
    "TV": 62,
    "Sports ball": 32,
    "Umbrella": 25,
}

# Custom vocabulary for YOLO-World.
# Person must remain at index 0.
WORLD_CLASSES = [
    "person",
    "bottle",
    "book",
    "backpack",
    "handbag",
    "suitcase",
    "cup",
    "scissors",
    "cell phone",
    "laptop",
    "keyboard",
    "remote control",
    "computer mouse",
    "television",
    "sports ball",
    "umbrella",
    "handgun",
    "cigarette",
    "sheet of paper",
    "wallet",
    "keys",
    "notebook",
]

WORLD_MODEL = "yolov8s-worldv2.pt"
