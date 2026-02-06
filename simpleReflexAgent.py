import matplotlib.pyplot as plt
import matplotlib.patches as patches
import time


#Define the 2x2 environment

environment = {
    "Room1" : "Clean",
    "Room2" : "Dirty",
    "Room3" : "Clean",
    "Room4" : "Dirty",
}

#Mappinf for grid positions
room_positions = {
    "Room1": (0, 1), #Top-left  
    "Room2": (1, 1), #Top-right
    "Room3": (0, 0), #Bottom-left
    "Room4": (1, 0), #Bottom-right
}

rooms = list(environment.keys())  #Creating a list of room names

agent_index = 0  #Starting position of the agent in Room1

def reflex_agent(state):
    """Simple reflex agent that decides action based on current room state."""
    if state == "Dirty":
        return "clean"
    else:
        return "move"
    
#function to visualize the environment 

def draw_evironment(env, agent_pos, step):
    fig, ax = plt.subplots()
    ax.set_xlim(0, 2)
    ax.set_ylim(0, 2)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(f"Step {step} - Agent in {rooms[agent_pos]}")

    for room, pos in room_positions.items():
        x, y = pos
        color = 'lightcoral' if env[room] == "Dirty" else 'lightgreen'
        rect = patches.Rectangle((x,y), 1, 1, linewidth=1, edgecolor='black', facecolor=color)
        ax.add_patch(rect)
        ax.text(pos[0] + 0.5, pos[1] + 0.5, room, ha='center', va='center')

    # Draw the agent
    agent_x, agent_y = room_positions[rooms[agent_pos]]
    agent_patch = patches.Circle((agent_x + 0.5, agent_y + 0.5), 0.2, color='blue')
    ax.add_patch(agent_patch)

    plt.pause(1)
    plt.close()

    # Main loop to run the agent in the environment

plt.ion()  # Enable interactive mode
steps = 8

for step in range(steps):
    current_room = rooms[agent_index]
    state = environment[current_room]
    action = reflex_agent(state)

    draw_evironment(environment, agent_index, step+1)

    if action == "clean": #If the agent decides to clean, update the environment
        environment[current_room] = "Clean"
    else:
        agent_index = (agent_index + 1) % len(rooms)  # Move to the next room

plt.ioff()  # Disable interactive mode
print("Simulation complete.")