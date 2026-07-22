import random

from analysis.joint_angle import calculate_angle



def squat_analysis(points):


    hip=points[24]

    knee=points[26]

    ankle=points[28]


    angle=calculate_angle(
        hip,
        knee,
        ankle
    )


    confidence=random.randint(
        45,
        95
    )


    if angle<90:

        feedback="Good squat depth"

    elif angle<130:

        feedback="Improve knee bending"

    else:

        feedback="Incorrect posture"


    return (
        feedback,
        angle,
        confidence
    )