# Mission 1 submission

- Name: (not provided)
- Student ID/email: (not provided)
- Section: (not provided)
- Algorithm: Q-learning
- Observations: cart_position, cart_velocity, pole_angle, pole_angular_velocity
- Actions: -10, 0, 10
- Reward function: 1 x alive each step + 1 x pole angle + 1 x pole angle + -8 x fell
- Steps balanced: 220
- Mean cart offset: 12.4% of half-track

## Explanations

### Reward

I chose this reward function because it rewards the agent for staying alive and keeping the pole upright. It also penalizes it for leaning too far or falling.

### Observation

I chose cart position, cart velocity, pole angle, and pole angular velocity because they allow the agent to understand where the cart is, how fast it is moving, which direction the pole is leaning, and how fast the pole is rotating. This information helps the agent decide which action to take to maintain balance.

### Action

I chose -10, 0, and +10 because they allow the agent to push the cart left, apply no force, or push the cart right.

### Policy_Map

The preferred push map shows which force the agent prefers based on the pole's angle and angular velocity. The state value map shows higher predicted rewards near zero angular velocity showing that the agebt might have learned to value stable states.