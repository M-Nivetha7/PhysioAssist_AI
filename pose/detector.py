import cv2
import mediapipe as mp


mp_pose = mp.solutions.pose


pose = mp_pose.Pose(
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)



def detect_pose(frame):

    rgb = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )


    result = pose.process(rgb)


    if result.pose_landmarks:


        landmarks = []


        for point in result.pose_landmarks.landmark:

            landmarks.append(
                [
                    point.x,
                    point.y,
                    point.visibility
                ]
            )


        return landmarks


    return None