# Mission 2 submission

- Name: (not provided)
- Student ID/email: (not provided)
- Section: (not provided)
- Algorithm: DQN
- Observations: cart_position, cart_velocity, pole_angle, pole_angular_velocity
- Actions: -10, 0, 10
- Reward function: 1 x alive each step + 1 x pole angle + 1 x pole angle + -8 x fell + 1 x cart position
- Steps balanced: 300
- Mean cart offset: 5.6% of half-track

## Explanations

### Reward

I chose this reward function to encourage the agent to keep the pole upright while keeping the cart near the center.

### Observation

I chose cart position, cart velocity, pole angle, and pole angular velocity because they give the agent information about the position and movement of both the cart and the pole.

### Action

I chose a left push (-10), no push (0), and a right push (+10) because they allow the agent to move in either direction or apply no additional force when a correction is unnecessary.

### Policy_Map

The preferred push map shows that the agent learned to apply different forces depending on the pole angle and angular velocity. The state value map shows higher predicted values around more stable states.