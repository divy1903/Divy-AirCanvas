import cv2
import numpy as np
from collections import deque
import time

print("Starting Divy's Crazy Paint App...")

def chill(x):
    pass

cv2.namedWindow("Color Tuning Panel")

cv2.createTrackbar("UH", "Color Tuning Panel", 130, 180, chill)
cv2.createTrackbar("US", "Color Tuning Panel", 255, 255, chill)
cv2.createTrackbar("UV", "Color Tuning Panel", 255, 255, chill)

cv2.createTrackbar("LH", "Color Tuning Panel", 90, 180, chill)
cv2.createTrackbar("LS", "Color Tuning Panel", 120, 255, chill)
cv2.createTrackbar("LV", "Color Tuning Panel", 70, 255, chill)

blue_stuff = [deque(maxlen=1024)]
green_stuff = [deque(maxlen=1024)]
red_stuff = [deque(maxlen=1024)]
yellow_stuff = [deque(maxlen=1024)]

blue_counter = 0
green_counter = 0
red_counter = 0
yellow_counter = 0

marker_colors = [
    (255, 0, 0),
    (0, 255, 0),
    (0, 0, 255),
    (0, 255, 255)
]

current_color = 0
brush_size = 5

magic_box = np.ones((7, 7), np.uint8)

canvas = np.zeros((471, 636, 3), dtype=np.uint8)

panel_color = (35, 35, 35)
text_color = (240, 240, 240)

canvas[:] = (15, 15, 15)

canvas = cv2.rectangle(canvas, (20, 10), (140, 60), panel_color, -1)
canvas = cv2.rectangle(canvas, (170, 10), (260, 60), marker_colors[0], -1)
canvas = cv2.rectangle(canvas, (290, 10), (380, 60), marker_colors[1], -1)
canvas = cv2.rectangle(canvas, (410, 10), (500, 60), marker_colors[2], -1)
canvas = cv2.rectangle(canvas, (530, 10), (620, 60), marker_colors[3], -1)

cv2.putText(canvas, "CLEAR", (45, 42),
            cv2.FONT_HERSHEY_DUPLEX, 0.7, text_color, 2)

cv2.putText(canvas, "BLUE", (188, 42),
            cv2.FONT_HERSHEY_DUPLEX, 0.6, (255, 255, 255), 2)

cv2.putText(canvas, "GREEN", (300, 42),
            cv2.FONT_HERSHEY_DUPLEX, 0.6, (255, 255, 255), 2)

cv2.putText(canvas, "RED", (435, 42),
            cv2.FONT_HERSHEY_DUPLEX, 0.6, (255, 255, 255), 2)

cv2.putText(canvas, "YELLOW", (540, 42),
            cv2.FONT_HERSHEY_DUPLEX, 0.55, (30, 30, 30), 2)

cv2.namedWindow("Divy's AirCanvas")

cam = cv2.VideoCapture(0)

cam.set(3, 1280)
cam.set(4, 720)

old_time = time.time()

while True:

    ok, img = cam.read()

    if not ok:
        break

    img = cv2.flip(img, 1)

    img = cv2.GaussianBlur(img, (11, 11), 0)

    hsv_img = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    uh = cv2.getTrackbarPos("UH", "Color Tuning Panel")
    us = cv2.getTrackbarPos("US", "Color Tuning Panel")
    uv = cv2.getTrackbarPos("UV", "Color Tuning Panel")

    lh = cv2.getTrackbarPos("LH", "Color Tuning Panel")
    ls = cv2.getTrackbarPos("LS", "Color Tuning Panel")
    lv = cv2.getTrackbarPos("LV", "Color Tuning Panel")

    upper_range = np.array([uh, us, uv])
    lower_range = np.array([lh, ls, lv])

    img = cv2.rectangle(img, (20, 10), (140, 60), panel_color, -1)
    img = cv2.rectangle(img, (170, 10), (260, 60), marker_colors[0], -1)
    img = cv2.rectangle(img, (290, 10), (380, 60), marker_colors[1], -1)
    img = cv2.rectangle(img, (410, 10), (500, 60), marker_colors[2], -1)
    img = cv2.rectangle(img, (530, 10), (620, 60), marker_colors[3], -1)

    cv2.putText(img, "CLEAR", (45, 42),
                cv2.FONT_HERSHEY_DUPLEX, 0.7, text_color, 2)

    cv2.putText(img, "BLUE", (188, 42),
                cv2.FONT_HERSHEY_DUPLEX, 0.6, (255, 255, 255), 2)

    cv2.putText(img, "GREEN", (300, 42),
                cv2.FONT_HERSHEY_DUPLEX, 0.6, (255, 255, 255), 2)

    cv2.putText(img, "RED", (435, 42),
                cv2.FONT_HERSHEY_DUPLEX, 0.6, (255, 255, 255), 2)

    cv2.putText(img, "YELLOW", (540, 42),
                cv2.FONT_HERSHEY_DUPLEX, 0.55, (30, 30, 30), 2)

    mask = cv2.inRange(hsv_img, lower_range, upper_range)

    mask = cv2.erode(mask, magic_box, iterations=2)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, magic_box)
    mask = cv2.dilate(mask, magic_box, iterations=2)

    shapes, _ = cv2.findContours(
        mask.copy(),
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    pointer = None

    if len(shapes) > 0:

        biggest_shape = sorted(
            shapes,
            key=cv2.contourArea,
            reverse=True
        )[0]

        if cv2.contourArea(biggest_shape) < 1200:
            continue

        ((x, y), radius) = cv2.minEnclosingCircle(biggest_shape)

        cv2.circle(img, (int(x), int(y)),
                   int(radius), (0, 255, 180), 2)

        data = cv2.moments(biggest_shape)

        if data['m00'] != 0:

            pointer = (
                int(data['m10'] / data['m00']),
                int(data['m01'] / data['m00'])
            )

            if pointer[1] <= 65:

                if 20 <= pointer[0] <= 140:

                    blue_stuff = [deque(maxlen=512)]
                    green_stuff = [deque(maxlen=512)]
                    red_stuff = [deque(maxlen=512)]
                    yellow_stuff = [deque(maxlen=512)]

                    blue_counter = 0
                    green_counter = 0
                    red_counter = 0
                    yellow_counter = 0

                    canvas[67:, :, :] = (15, 15, 15)

                elif 170 <= pointer[0] <= 260:
                    current_color = 0

                elif 290 <= pointer[0] <= 380:
                    current_color = 1

                elif 410 <= pointer[0] <= 500:
                    current_color = 2

                elif 530 <= pointer[0] <= 620:
                    current_color = 3

            else:

                if current_color == 0:
                    blue_stuff[blue_counter].appendleft(pointer)

                elif current_color == 1:
                    green_stuff[green_counter].appendleft(pointer)

                elif current_color == 2:
                    red_stuff[red_counter].appendleft(pointer)

                elif current_color == 3:
                    yellow_stuff[yellow_counter].appendleft(pointer)

    else:

        blue_stuff.append(deque(maxlen=512))
        blue_counter += 1

        green_stuff.append(deque(maxlen=512))
        green_counter += 1

        red_stuff.append(deque(maxlen=512))
        red_counter += 1

        yellow_stuff.append(deque(maxlen=512))
        yellow_counter += 1

    all_drawings = [
        blue_stuff,
        green_stuff,
        red_stuff,
        yellow_stuff
    ]

    for i in range(len(all_drawings)):

        for j in range(len(all_drawings[i])):

            for k in range(1, len(all_drawings[i][j])):

                if all_drawings[i][j][k - 1] is None or \
                   all_drawings[i][j][k] is None:
                    continue

                cv2.line(
                    img,
                    all_drawings[i][j][k - 1],
                    all_drawings[i][j][k],
                    marker_colors[i],
                    brush_size
                )

                cv2.line(
                    canvas,
                    all_drawings[i][j][k - 1],
                    all_drawings[i][j][k],
                    marker_colors[i],
                    brush_size
                )

    new_time = time.time()
    fps = int(1 / (new_time - old_time))
    old_time = new_time

    cv2.putText(img, f"FPS: {fps}", (10, 450),
                cv2.FONT_HERSHEY_DUPLEX,
                0.7, (0, 255, 180), 2)

    cv2.putText(img, "DIVY AIRCANVAS", (180, 455),
                cv2.FONT_HERSHEY_DUPLEX,
                0.8, (0, 255, 180), 2)

    cv2.imshow("Camera", img)
    cv2.imshow("Divy's AirCanvas", canvas)

    key = cv2.waitKey(1) & 0xFF

    if key == ord("q"):
        break

    if key == ord("s"):
        cv2.imwrite("my_masterpiece.png", canvas)
        print("Art saved successfully!")

cam.release()
cv2.destroyAllWindows()