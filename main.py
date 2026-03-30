class LifeSimEnv:
    def __init__(self):
        self.reset()

    def reset(self):
        self.time = 10
        self.energy = 10
        self.health = 10
        self.money = 0
        return self.state()

    def state(self):
        return {
            "time": self.time,
            "energy": self.energy,
            "health": self.health,
            "money": self.money
        }

    def step(self, action):
        if action == "work":
            self.money += 10
            self.energy -= 3
            self.health -= 1
            self.time -= 2

        elif action == "eat":
            self.health += 3
            self.money -= 5
            self.time -= 1

        elif action == "rest":
            self.energy += 4
            self.time -= 1

        # keep values realistic
        self.energy = max(0, min(self.energy, 15))
        self.health = max(0, min(self.health, 15))

        # reward = balanced life
        reward = (
            self.money * 0.3 +
            self.health * 0.4 +
            self.energy * 0.3
        )

        done = self.time <= 0 or self.health <= 0
        return self.state(), reward, done


# ------------------ TASK GRADERS ------------------

def grade_easy(env):
    return min(env.money / 20, 1.0)

def grade_medium(env):
    score = env.health + env.energy
    return min(score / 20, 1.0)

def grade_hard(env):
    score = env.money + env.health + env.energy
    return min(score / 40, 1.0)


# ------------------ BASELINE AGENT ------------------

def run_agent():
    env = LifeSimEnv()
    state = env.reset()

    total_reward = 0

    while True:
        # simple logic
        if state["energy"] < 4:
            action = "rest"
        elif state["health"] < 5:
            action = "eat"
        else:
            action = "work"

        state, reward, done = env.step(action)
        total_reward += reward

        if done:
            break

    return env, total_reward


# ------------------ MAIN ------------------

if __name__ == "__main__":
    env, total_reward = run_agent()

    print("Final State:", env.state())
    print("Total Reward:", total_reward)

    print("\nTask Scores:")
    print("Easy:", grade_easy(env))
    print("Medium:", grade_medium(env))
    print("Hard:", grade_hard(env))
