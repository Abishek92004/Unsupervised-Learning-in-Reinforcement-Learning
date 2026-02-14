from environment.grid_world import GridWorld
from exploration.state_memory import StateMemory
from exploration.intrinsic_reward import IntrinsicReward
from skills.skill_sampler import SkillSampler
from skills.skill_policy import SkillPolicy

# ========== SETUP ==========
env = GridWorld()
memory = StateMemory()
intrinsic = IntrinsicReward()

sampler = SkillSampler(num_skills=3)
policy = SkillPolicy()

skill_z = sampler.sample()

# ========== LOG STRUCTURE ==========
log = {
    "skill": skill_z,
    "positions": [],
    "actions": [],
    "intrinsic_rewards": [],
    "unique_states": [],
}

# ========== RUN ==========
state = env.reset()
memory.add(state)

log["positions"].append(state["position"])
log["unique_states"].append(memory.count())

total_intrinsic_reward = 0.0

for step in range(20):
    action = policy.get_action(skill_z, step)
    state = env.step(action)

    is_new = memory.is_new(state)
    reward = intrinsic.compute(is_new)

    if is_new:
        memory.add(state)

    total_intrinsic_reward += reward

    # log everything
    log["positions"].append(state["position"])
    log["actions"].append(action)
    log["intrinsic_rewards"].append(reward)
    log["unique_states"].append(memory.count())

# ========== SUMMARY ==========
print("\n===== RUN SUMMARY =====")
print("Skill z:", log["skill"])
print("Total Intrinsic Reward:", total_intrinsic_reward)
print("Unique States Visited:", memory.count())

print("\nTrajectory:")
for i, pos in enumerate(log["positions"]):
    print(i, "->", pos)
