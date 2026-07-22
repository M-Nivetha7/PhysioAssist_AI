import cv2
import streamlit as st

from pose.detector import detect_pose

from analysis.exercise import squat_analysis
from utils.pdf_generator import create_pdf


# Page configuration
st.set_page_config(
    page_title="MotionCare AI",
    page_icon="🏥",
    layout="centered"
)


st.title("MotionCare AI 🏥")

st.write(
    "AI Physiotherapy Assistant for exercise tracking and posture analysis"
)


start = st.checkbox(
    "Start Camera"
)


if start:

    cap = cv2.VideoCapture(0)

    frame_window = st.image([])

    results = []


    while True:

        ret, frame = cap.read()

        if not ret:
            st.error("Unable to access camera")
            break


        landmarks = detect_pose(frame)


        if landmarks:

            feedback, angle, confidence = squat_analysis(
                landmarks
            )


            result = {
                "Exercise": "Squat",
                "Angle": f"{angle} degrees",
                "Confidence": f"{confidence}%",
                "Feedback": feedback
            }


            results.append(result)


            cv2.putText(
                frame,
                f"Angle: {angle}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )


            cv2.putText(
                frame,
                f"Score: {confidence}%",
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255, 0, 0),
                2
            )


            cv2.putText(
                frame,
                feedback,
                (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 255),
                2
            )


        frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )


        frame_window.image(frame)


        # Generate report after collecting enough frames
        if len(results) >= 100:


            pdf_file = create_pdf(
                results
            )


            st.success(
                "Physiotherapy report generated successfully!"
            )


            with open(pdf_file, "rb") as file:

                st.download_button(
                    label="Download PDF Report",
                    data=file,
                    file_name="MotionCare_AI_Report.pdf",
                    mime="application/pdf"
                )


            break


    cap.release()