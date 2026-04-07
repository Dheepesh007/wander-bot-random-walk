import random

# Current direction (in degrees)
direction = 0

# Random walk (choose 90° turn)
def random_walk():
    global direction
    angle = 90  # fixed random angle as given
    
    # randomly choose left or right
    turn = random.choice([-angle, angle])
    
    direction = (direction + turn) % 360
    print("New Direction:", direction, "degrees")

# Run once
random_walk()

print("Output: Direction Updated")
