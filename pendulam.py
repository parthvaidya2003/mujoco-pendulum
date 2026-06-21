import time
import mujoco
import mujoco.viewer

model = mujoco.MjModel.from_xml_path("pendulum.xml")
data = mujoco.MjData(model)

data.qpos[0] = 1.5
mujoco.mj_forward(model, data)

with mujoco.viewer.launch_passive(model, data) as viewer:

    start = time.time()

    while viewer.is_running():

        simstart = data.time

        while data.time - simstart < 1.0/60.0:
            mujoco.mj_step(model, data)

        viewer.sync()

        elapsed = time.time() - start
        print(data.time)
        if data.time > elapsed:
            time.sleep(data.time - elapsed)