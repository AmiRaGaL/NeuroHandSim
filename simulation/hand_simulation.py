import pybullet as p
import pybullet_data
import time
import keyboard

# ========== Finger → Joint mapping ==========
FINGER_JOINTS = {
    "thumb": ["thumb_ABD", "thumb_MCP", "thumb_PIP", "thumb_DIP"],
    "index": ["index_ABD", "index_MCP", "index_PIP", "index_DIP"],
    "middle": ["middle_MCP", "middle_PIP", "middle_DIP"],  # no ABD
    "ring": ["ring_ABD", "ring_MCP", "ring_PIP", "ring_DIP"],
    "pinky": ["pinky_ABD", "pinky_MCP", "pinky_PIP", "pinky_DIP"],
}

# ========== Gesture helpers ==========
def set_finger(hand, finger_name, value):
    for j in range(p.getNumJoints(hand)):
        name = p.getJointInfo(hand, j)[1].decode("utf-8")
        if name in FINGER_JOINTS[finger_name]:
            p.setJointMotorControl2(hand, j, p.POSITION_CONTROL,
                                    targetPosition=value, force=5)

def open_hand(hand):
    for finger in FINGER_JOINTS:
        set_finger(hand, finger, 0.0)

def close_hand(hand):
    for finger in FINGER_JOINTS:
        set_finger(hand, finger, 1.0)

def point_hand(hand):
    set_finger(hand, "index", 0.0)
    for f in ["thumb", "middle", "ring", "pinky"]:
        set_finger(hand, f, 1.0)

def peace_sign(hand):
    set_finger(hand, "index", 0.0)
    set_finger(hand, "middle", 0.0)
    for f in ["thumb", "ring", "pinky"]:
        set_finger(hand, f, 1.0)

def rest_hand(hand):
    """Slightly bent fingers (more natural idle pose)."""
    set_finger(hand, "thumb", 0.3)
    set_finger(hand, "index", 0.2)
    set_finger(hand, "middle", 0.25)
    set_finger(hand, "ring", 0.25)
    set_finger(hand, "pinky", 0.2)

# ========== Movement / Reset ==========
initial_hand_pos = [0, 0, 0.2]
initial_cube_pos = [0.25, 0, 0.05]

hand_pos = initial_hand_pos.copy()

def move_hand(hand, dx=0, dy=0, dz=0):
    hand_pos[0] += dx
    hand_pos[1] += dy
    hand_pos[2] += dz
    p.resetBasePositionAndOrientation(hand, hand_pos, [0, 0, 0, 1])

def reset_scene(hand, cube):
    global hand_pos
    hand_pos = initial_hand_pos.copy()
    p.resetBasePositionAndOrientation(hand, hand_pos, [0, 0, 0, 1])
    p.resetBasePositionAndOrientation(cube, initial_cube_pos, [0, 0, 0, 1])
    p.resetBaseVelocity(cube, [0, 0, 0], [0, 0, 0])
    open_hand(hand)

# ========== Simulation setup ==========
def main():
    global hand_pos

    p.connect(p.GUI)
    p.setAdditionalSearchPath(pybullet_data.getDataPath())
    p.setGravity(0, 0, -9.81)
    p.loadURDF("plane.urdf")

    objects = p.loadMJCF("simulation/MPL/MPL.xml")
    hand = objects[0]
    p.resetBasePositionAndOrientation(hand, hand_pos, [0, 0, 0, 1])
    p.changeDynamics(hand, -1, mass=0)

    cube = p.loadURDF("cube.urdf", basePosition=initial_cube_pos, globalScaling=0.05)

    p.resetDebugVisualizerCamera(cameraDistance=0.6, cameraYaw=40,
                                 cameraPitch=-30, cameraTargetPosition=[0.05, 0, 0.2])

    print("\nControls:")
    print("  [o] Open hand")
    print("  [c] Close hand (grasp cube)")
    print("  [i] Point")
    print("  [p] Peace sign ✌️")
    print("  [t] Rest pose")
    print("  [Arrow keys] Move hand (⬆️⬇️⬅️➡️)")
    print("  [u/j] or [PageUp/PageDown] Up / Down")
    print("  [r] Reset scene (hand + cube)")
    print("  [x] Quit\n")

    move_step = 0.002

    running = True
    while running:
        # Gestures
        if keyboard.is_pressed("o"):
            open_hand(hand); time.sleep(0.2)
        elif keyboard.is_pressed("c"):
            close_hand(hand); time.sleep(0.2)
        elif keyboard.is_pressed("i"):
            point_hand(hand); time.sleep(0.2)
        elif keyboard.is_pressed("p"):
            peace_sign(hand); time.sleep(0.2)
        elif keyboard.is_pressed("t"):
            rest_hand(hand); time.sleep(0.2)

        # Movement
        if keyboard.is_pressed("up"):    move_hand(hand, dx= move_step)
        if keyboard.is_pressed("down"):  move_hand(hand, dx=-move_step)
        if keyboard.is_pressed("left"):  move_hand(hand, dy= move_step)
        if keyboard.is_pressed("right"): move_hand(hand, dy=-move_step)
        if keyboard.is_pressed("u") or keyboard.is_pressed("page up"):   move_hand(hand, dz= move_step)
        if keyboard.is_pressed("j") or keyboard.is_pressed("page down"): move_hand(hand, dz=-move_step)

        # Reset
        if keyboard.is_pressed("r"):
            reset_scene(hand, cube)
            print("Scene reset: hand + cube")
            time.sleep(0.3)

        # Quit
        if keyboard.is_pressed("x"):
            running = False

        p.stepSimulation()
        time.sleep(1. / 240.)

    p.disconnect()

if __name__ == "__main__":
    main()
