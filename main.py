import cv2
import numpy as np
import glob
import os

# --------------------------------------------------
# Configuration
# --------------------------------------------------

# Folder that contains input images
IMAGE_FOLDER = "image_folder"

# Minimum pixel area required to consider a region as a fire threat
MIN_FIRE_AREA = 150

# HSV color range for fire-like colors (orange / yellow)
LOWER_FIRE = np.array([10, 100, 100])
UPPER_FIRE = np.array([25, 255, 255])

# Morphological kernel size
KERNEL = np.ones((5, 5), np.uint8)

# --------------------------------------------------
# Load images
# --------------------------------------------------

images = glob.glob(os.path.join(IMAGE_FOLDER, "*.jpg"))

if not images:
    print("[ERROR] No .jpg images found in the image_folder.")
    exit()

# --------------------------------------------------
# Fire Detection Function
# --------------------------------------------------

def detect_fire(image_path):
    """
    Detects potential fire regions in a single image using
    classical image processing techniques.

    Steps:
    1. Read image
    2. Convert to HSV color space
    3. Apply fire color threshold
    4. Remove noise using morphology
    5. Detect connected regions
    6. Evaluate regions based on area
    """

    # Read image from disk
    frame = cv2.imread(image_path)
    if frame is None:
        print(f"[ERROR] Could not read image: {image_path}")
        return

    filename = os.path.splitext(os.path.basename(image_path))[0]

    # --------------------------------------------------
    # Step 1: Save original image
    # --------------------------------------------------
    cv2.imwrite(
        os.path.join(IMAGE_FOLDER, f"{filename}_step1_original.jpg"),
        frame
    )

    # --------------------------------------------------
    # Step 2: Convert BGR to HSV
    # --------------------------------------------------
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    cv2.imwrite(
        os.path.join(IMAGE_FOLDER, f"{filename}_step2_hsv.jpg"),
        hsv
    )

    # --------------------------------------------------
    # Step 3: Fire color masking (pixel-level detection)
    # --------------------------------------------------
    # Pixels within the specified HSV range are marked as white (255)
    # All other pixels are marked as black (0)
    mask_fire = cv2.inRange(hsv, LOWER_FIRE, UPPER_FIRE)

    cv2.imwrite(
        os.path.join(IMAGE_FOLDER, f"{filename}_step3_mask.jpg"),
        mask_fire
    )

    # --------------------------------------------------
    # Step 4: Morphological operations (noise removal)
    # --------------------------------------------------
    # MORPH_OPEN removes small isolated pixels
    # MORPH_DILATE strengthens connected fire regions
    mask_clean = cv2.morphologyEx(mask_fire, cv2.MORPH_OPEN, KERNEL)
    mask_clean = cv2.morphologyEx(mask_clean, cv2.MORPH_DILATE, KERNEL)

    cv2.imwrite(
        os.path.join(IMAGE_FOLDER, f"{filename}_step4_morphology.jpg"),
        mask_clean
    )

    # --------------------------------------------------
    # Step 5: Connected region detection
    # --------------------------------------------------
    # Neighboring fire-colored pixels are grouped into regions
    contours, _ = cv2.findContours(
        mask_clean,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    fire_detected = False

    # --------------------------------------------------
    # Step 6: Area-based threat evaluation
    # --------------------------------------------------
    for contour in contours:
        area = cv2.contourArea(contour)

        # Ignore very small regions (noise or single pixels)
        if area < MIN_FIRE_AREA:
            continue

        # Region is large enough to be considered a fire candidate
        x, y, w, h = cv2.boundingRect(contour)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)

        fire_detected = True

    # --------------------------------------------------
    # Step 7: Visualization and result annotation
    # --------------------------------------------------
    if fire_detected:
        cv2.putText(
            frame,
            "FIRE DETECTED!",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            3
        )
        print(f"[ALERT] {os.path.basename(image_path)} -> Fire detected.")
    else:
        cv2.putText(
            frame,
            "NO FIRE DETECTED",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            3
        )
        print(f"[OK] {os.path.basename(image_path)} -> No fire detected.")

    # Save final result
    cv2.imwrite(
        os.path.join(IMAGE_FOLDER, f"{filename}_step5_result.jpg"),
        frame
    )

    # Display result (manual inspection)
    cv2.imshow("Fire Detection Result", frame)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# --------------------------------------------------
# Run detection for all images
# --------------------------------------------------

for image_path in sorted(images):
    detect_fire(image_path)
