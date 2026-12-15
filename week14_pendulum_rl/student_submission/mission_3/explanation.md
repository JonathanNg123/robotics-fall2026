# Mission 3 submission

- Name: (not provided)
- Student ID/email: (not provided)
- Section: (not provided)
- Algorithm: Q-learning
- Observations: animal_distance, cart_position, cart_velocity, pole_angle, pole_angular_velocity
- Actions: -10, 0, 10
- Reward function: 1 x alive each step + 1 x pole angle + 1 x pole angle + -8 x fell + 1 x cart position
- Steps balanced: 125
- Mean cart offset: 34.0% of half-track

## Explanations

### Reward

I chose this reward function to encourage the agent to keep the pole upright and avoid the animal. The agent was awarded for surviving each step and penalized for tilting the pole, falling, or making contact with the animal.

### Observation

I chose cart position, cart velocity, pole angle, and pole angular velocity because they provide the information needed to balance the pole.

### Action

I chose left push (-10), no push (0), and right push (+10) because they allow the agent to move in either direction or apply no additional force when necessary.

### Policy_Map

The preferred force map shows that the agent prefers a negative force of -10. The state value map shows higher predicted rewards when the pole has a positive angle and a low angular velocity. However, many states have low or zero predicted values. This means that the agent has not fully explored all possible situations.