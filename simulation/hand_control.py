import pybullet as p

# === Predefined Gestures (joint name → angle in radians) ===
# Angles tuned for your URDF (0 = straight, ~1.0 = curled)
POSES = {
    "open": {
        "thumb_base": 0, "thumb_mid": 0,
        "index_base": 0, "index_mid": 0,
        "middle_base": 0, "middle_mid": 0,
        "ring_base": 0, "ring_mid": 0,
        "pinky_base": 0, "pinky_mid": 0,
    },
    "close": {
        "thumb_base": 1.0, "thumb_mid": 1.0,
        "index_base": 1.0, "index_mid": 1.0,
        "middle_base": 1.0, "middle_mid": 1.0,
        "ring_base": 1.0, "ring_mid": 1.0,
        "pinky_base": 1.0, "pinky_mid": 1.0,
    },
    "point": {
        "thumb_base": 1.0, "thumb_mid": 1.0,
        "index_base": 0,   "index_mid": 0,   # index straight
        "middle_base": 1.0, "middle_mid": 1.0,
        "ring_base": 1.0,   "ring_mid": 1.0,
        "pinky_base": 1.0,  "pinky_mid": 1.0,
    },
    "peace": {
        "thumb_base": 1.0, "thumb_mid": 1.0,
        "index_base": 0,   "index_mid": 0,   # index straight
        "middle_base": 0,  "middle_mid": 0,  # middle straight
        "ring_base": 1.0,  "ring_mid": 1.0,
        "pinky_base": 1.0, "pinky_mid": 1.0,
    },
    "rest": {
        "thumb_base": 0.3, "thumb_mid": 0.2,
        "index_base": 0.2, "index_mid": 0.1,
        "middle_base": 0.25, "middle_mid": 0.15,
        "ring_base": 0.25, "ring_mid": 0.15,
        "pinky_base": 0.2, "pinky_mid": 0.1,
    },
}

def set_pose(hand_id, pose_name):
    """
    Apply a predefined gesture (pose) to the hand.
    - hand_id: PyBullet body unique ID
    - pose_name: one of 'open', 'close', 'point', 'peace', 'rest'
    """
    if pose_name not in POSES:
        print(f"[WARN] Pose '{pose_name}' not defined")
        return
    targets = POSES[pose_name]
    for j in range(p.getNumJoints(hand_id)):
        joint_name = p.getJointInfo(hand_id, j)[1].decode("utf-8")
        if joint_name in targets:
            p.setJointMotorControl2(
                bodyUniqueId=hand_id,
                jointIndex=j,
                controlMode=p.POSITION_CONTROL,
                targetPosition=targets[joint_name],
                force=1.0
            )

# === Convenience Wrappers ===
def open_hand(hand_id):
    set_pose(hand_id, "open")

def close_hand(hand_id):
    set_pose(hand_id, "close")

def point_hand(hand_id):
    set_pose(hand_id, "point")

def peace_sign(hand_id):
    set_pose(hand_id, "peace")

def rest_hand(hand_id):
    set_pose(hand_id, "rest")
