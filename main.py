import cv2
from cv2 import aruco


def draw_tag_annotations(frame, corners, ids):
    aruco.drawDetectedMarkers(frame, corners, ids)

    for tag_corners, tag_id in zip(corners, ids):
        points = tag_corners[0]
        center_x, center_y = points.mean(axis=0)
        center = (int(center_x), int(center_y))

        cv2.circle(frame, center, 6, (0, 255, 0), -1)
        label = f"ID {int(tag_id)} @ ({center[0]}, {center[1]})"
        text_origin = (center[0] + 10, center[1] - 10)
        cv2.putText(
            frame,
            label,
            text_origin,
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2,
            cv2.LINE_AA,
        )


def main():
    dictionary = aruco.getPredefinedDictionary(aruco.DICT_APRILTAG_16h5)
    parameters = aruco.DetectorParameters()
    detector = aruco.ArucoDetector(dictionary, parameters)

    capture = cv2.VideoCapture(0)
    if not capture.isOpened():
        raise SystemExit("Webkamera se nepodařilo otevřít.")

    try:
        while True:
            success, frame = capture.read()
            if not success:
                print("Snímek se nepodařilo získat z webkamery.")
                break

            grayscale = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            corners, ids, _ = detector.detectMarkers(grayscale)

            if ids is not None:
                draw_tag_annotations(frame, corners, ids)
                for tag_corners, tag_id in zip(corners, ids):
                    center_x, center_y = tag_corners[0].mean(axis=0)
                    center = (int(center_x), int(center_y))
                    print(f"ID {int(tag_id)}: střed v obraze {center}")

            cv2.imshow("AprilTag 16h5", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        capture.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
