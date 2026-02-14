# -*- coding: utf-8 -*-

import matplotlib.pyplot as plt

from environment.grid_world import GridWorld
from skills.skill_policy import SkillPolicy
from skills.skill_sampler import SkillSampler
from exploration.state_memory import StateMemory
from exploration.intrinsic_reward import IntrinsicReward


# ---------- NORMAL RL BASELINE ----------
def run_normal_rl(steps=30):
    """
    Normal RL baseline:
    reward = forward progress
    policy = always move forward
    """
    env = GridWorld()
    state = env.reset()

    trajectory = [state["position"]]

    for _ in range(steps):
        # Normal RL policy: always go forward
        state = env.step("forward")
        trajectory.append(state["position"])

    return trajectory


# ---------- USL (SKILL-BASED) ----------
def run_usl(skill_z, steps=30):
    """
    Unsupervised RL with skill conditioning + curiosity
    """
    env = GridWorld()
    policy = SkillPolicy()
    memory = StateMemory()
    intrinsic = IntrinsicReward()

    state = env.reset()
    memory.add(state)

    trajectory = [state["position"]]

    for step in range(steps):
        action = policy.get_action(skill_z, step)
        state = env.step(action)

        if memory.is_new(state):
            memory.add(state)
            intrinsic.compute(True)

        trajectory.append(state["position"])

    return trajectory


# ---------- PLOTTING ----------
def plot_split_screen(normal_traj, usl_traj, skill_z):
    fig, axes = plt.subplots(1, 2, figsize=(12, 6))

    # Normal RL plot
    x_n, y_n = zip(*normal_traj)
    axes[0].plot(x_n, y_n, marker="o")
    axes[0].set_title("Normal RL (Task Reward)")
    axes[0].set_xlabel("X (Lateral)")
    axes[0].set_ylabel("Y (Forward)")
    axes[0].grid(True)

    # USL plot
    x_u, y_u = zip(*usl_traj)
    axes[1].plot(x_u, y_u, marker="o")
    axes[1].set_title("USL (Skill z = " + str(skill_z) + ")")
    axes[1].set_xlabel("X (Lateral)")
    axes[1].set_ylabel("Y (Forward)")
    axes[1].grid(True)

    plt.suptitle("Normal RL vs Unsupervised Skill Learning", fontsize=14)
    plt.tight_layout()
    plt.show()


# ---------- MAIN ----------
if __name__ == "__main__":
    normal_traj = run_normal_rl()

    sampler = SkillSampler(num_skills=3)
    skill_z = sampler.sample()
    usl_traj = run_usl(skill_z)

    plot_split_screen(normal_traj, usl_traj, skill_z)
