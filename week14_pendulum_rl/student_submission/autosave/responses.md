# Autosaved RL pendulum responses

- Name: (not provided)
- Student ID/email: (not provided)
- Section: (not provided)

## Reflective check-ins

### action_demo_takeaway

Without a zero-force action, the agent can never stop applying force. It must always push either left or right even if the pole is already balanced.

### algorithm_policy_map_texture

The Q-table map looks blockier because it divides observations into separate blocks and stores values independently. The DQN map looks smoother because it uses a static network that can generalize between similar states.

### algorithm_table_size

**Choice:** It has 8 times as many rows

### background_design_parts

The agent observes the pole angle to see how far it is leaning. It can push the cart to the left or right to correct the pole's balance. A reward for keeping the pole upright encourages the agent to maintain its balance for as long as possible.

### ethical_observation_vs_reward

The agent can observe the animal, but it will not necessarily learn to avoid it unless contact negatively affects its reward or ends the episode.

### evaluation_replay_curve_DQN_170

The CartPole score reached approximately 300 steps. In the replay, the agent kept the pole balanced for 300 steps which was similar to its best performance during training.

### evaluation_replay_curve_Q-learning_120

The CartPole rolling score reached approximately 53 steps before dropping to around 36 steps. In the replay, the agent balanced for 125 steps which was longer than the rolling score near the end of training.

### observation_demo_takeaway

My longest run used cart position, cart velocity, and pole angular velocity only. It balanced for 180 out of 300 steps. This is a lot compared to 48 steps with all four observations and 10 steps with only pole angle and pole angular velocity. Extra observations can hurt Q-learning because they increase the number of possible states in the Q-table.

### pendulum_state_variables

The pole angle tells me how far the pole is leaning to the right, while the pole angular velocity tells me how fast and in which direction the pole is still rotating.

### policy_map_reading_DQN_170

In the red region where the pole angle is approximately 5 degrees and the angular velocity is positive 2, the agent prefers a positive force of +10. This means the cart pushes to the right.

### policy_map_reading_Q-learning_120

In the blue region where the pole angle is approximately 5 degrees and the angular velocity is approximately 0.5, the agent prefers a negative force of -10 meaning it pushes the cart to the left.

### reward_abs_angle

A signed pole angle would reward leaning in one direction. Using absolute value will peanlize leaning in both directions. This will encourage the agent to keep the pole upright.

### reward_demo_objective

The two agents had different reward functions. The first agent was rewarded for keeping the pole upright while the second agent was rewarded for rotating the pole quickly.

## Mission explanations

### mission_1

**Reward:** I chose this reward function because it rewards the agent for staying alive and keeping the pole upright. It also penalizes it for leaning too far or falling.

**Observation:** I chose cart position, cart velocity, pole angle, and pole angular velocity because they allow the agent to understand where the cart is, how fast it is moving, which direction the pole is leaning, and how fast the pole is rotating. This information helps the agent decide which action to take to maintain balance.

**Action:** I chose -10, 0, and +10 because they allow the agent to push the cart left, apply no force, or push the cart right.

**Policy Map:** The preferred push map shows which force the agent prefers based on the pole's angle and angular velocity. The state value map shows higher predicted rewards near zero angular velocity showing that the agebt might have learned to value stable states.

### mission_2

**Reward:** I chose this reward function to encourage the agent to keep the pole upright while keeping the cart near the center.

**Observation:** I chose cart position, cart velocity, pole angle, and pole angular velocity because they give the agent information about the position and movement of both the cart and the pole.

**Action:** I chose a left push (-10), no push (0), and a right push (+10) because they allow the agent to move in either direction or apply no additional force when a correction is unnecessary.

**Policy Map:** The preferred push map shows that the agent learned to apply different forces depending on the pole angle and angular velocity. The state value map shows higher predicted values around more stable states.

### mission_3

**Reward:** I chose this reward function to encourage the agent to keep the pole upright and avoid the animal. The agent was awarded for surviving each step and penalized for tilting the pole, falling, or making contact with the animal.

**Observation:** I chose cart position, cart velocity, pole angle, and pole angular velocity because they provide the information needed to balance the pole.

**Action:** I chose left push (-10), no push (0), and right push (+10) because they allow the agent to move in either direction or apply no additional force when necessary.

**Policy Map:** The preferred force map shows that the agent prefers a negative force of -10. The state value map shows higher predicted rewards when the pole has a positive angle and a low angular velocity. However, many states have low or zero predicted values. This means that the agent has not fully explored all possible situations.

## Final reflection

This activity helped me better understand how reinforcement learning works and how an agent learns through rewards, penalties, and repeated training. What stood out to me was how changing the reward function and observations could significantly affect the agent's behavior without directly programming every movement. This activity taught me that giving a robot information about its surroundings does not necessarily mean it will act responsibly. Developers must consider safety and ethical concerns when designing the objectives that robots learn from. Passing a mission also does not guarantee that the robot will behave correctly in every situation.
