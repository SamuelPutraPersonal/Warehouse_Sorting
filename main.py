# main.py

import matplotlib.pyplot as plt
import numpy as np
import time

# Import classes and functions from other files
from models import Package, Robot
from utils import a_star_pathfinding

# --- Simulation Parameters ---
WAREHOUSE_WIDTH = 20
WAREHOUSE_HEIGHT = 15
PACKAGE_INTAKE = (0, 7)  # The intake area where packages appear
SORTING_BINS = [(19, 2), (19, 7), (19, 12)]  # Locations of sorting bins

# Create the warehouse grid (for now, just empty space)
warehouse_grid = [
    ["." for _ in range(WAREHOUSE_WIDTH)] for _ in range(WAREHOUSE_HEIGHT)
]


# --- Simulation Logic ---
def update_robot_state(robot, packages):
    """
    Updates the state of a single robot based on its current status.
    """
    if robot.status == "idle":
        for p in packages:
            if p.status == "unassigned":
                p.status = "assigned"
                p.location = PACKAGE_INTAKE
                robot.current_task = p
                robot.status = "moving_to_pickup"
                robot.path = a_star_pathfinding(
                    warehouse_grid, robot.location, PACKAGE_INTAKE
                )
                print(f"🤖 Robot {robot.robot_id} assigned to Package {p.package_id}.")
                break

    if robot.status == "moving_to_pickup":
        if not robot.path:
            # Arrived at the pickup location
            print(f"🤖 Robot {robot.robot_id} arrived at pickup location.")
            robot.current_task.location = robot.location
            robot.status = "moving_to_sort"
            robot.path = a_star_pathfinding(
                warehouse_grid, robot.location, robot.current_task.destination
            )
        else:
            robot.location = robot.path.pop(0)

    elif robot.status == "moving_to_sort":
        if not robot.path:
            # Arrived at the sorting bin
            print(
                f"📦 Robot {robot.robot_id} sorted Package {robot.current_task.package_id}."
            )
            robot.current_task.location = robot.location
            robot.current_task.status = "sorted"
            robot.current_task = None
            robot.status = "idle"
        else:
            robot.location = robot.path.pop(0)
            robot.current_task.location = robot.location


# --- Visualization with Matplotlib ---
def setup_plot():
    """
    Initializes the plot for the simulation.
    """
    fig, ax = plt.subplots(figsize=(10, 8))
    ax.set_title("Warehouse Sorting Simulation")
    ax.set_xlim(-1, WAREHOUSE_WIDTH)
    ax.set_ylim(-1, WAREHOUSE_HEIGHT)
    ax.set_xticks(np.arange(0, WAREHOUSE_WIDTH, 1))
    ax.set_yticks(np.arange(0, WAREHOUSE_HEIGHT, 1))
    ax.grid(True)
    return fig, ax


def update_plot(fig, ax, robots, packages):
    """
    Updates the plot for the current simulation state.
    """
    ax.clear()
    ax.set_title("Warehouse Sorting Simulation")
    ax.set_xlim(-1, WAREHOUSE_WIDTH)
    ax.set_ylim(-1, WAREHOUSE_HEIGHT)
    ax.grid(True)

    # Plot sorting bins
    bin_x = [bin_loc[0] for bin_loc in SORTING_BINS]
    bin_y = [bin_loc[1] for bin_loc in SORTING_BINS]
    ax.scatter(
        bin_x, bin_y, marker="s", s=200, color="green", alpha=0.7, label="Sorting Bins"
    )

    # Plot intake area
    ax.scatter(
        PACKAGE_INTAKE[0],
        PACKAGE_INTAKE[1],
        marker="o",
        s=200,
        color="orange",
        alpha=0.7,
        label="Package Intake",
    )

    # Plot robots
    robot_x = [r.location[0] for r in robots]
    robot_y = [r.location[1] for r in robots]
    ax.scatter(robot_x, robot_y, marker="s", s=150, color="blue", label="Robots")

    # --- NEW CODE: Add a label for each robot ---
    for robot in robots:
        label = f"Robot {robot.robot_id}"
        ax.text(
            robot.location[0],
            robot.location[1] - 0.75,  # Adjust y-position to be below the icon
            label,
            ha="center",
            va="top",
            fontsize=8,
            color="black",
        )
    # --- END OF NEW CODE ---

    # Plot packages (only if they are not sorted yet)
    package_x = [p.location[0] for p in packages if p.location and p.status != "sorted"]
    package_y = [p.location[1] for p in packages if p.location and p.status != "sorted"]
    ax.scatter(package_x, package_y, marker="p", s=100, color="red", label="Packages")

    ax.legend(loc="upper left")
    plt.draw()
    # We use plt.pause for a continuous, non-blocking plot update
    plt.pause(0.2)


# --- Main Simulation Loop ---
def run_simulation():
    """
    Runs one full simulation cycle.
    """
    packages = [
        Package(package_id=1, destination=SORTING_BINS[0]),
        Package(package_id=2, destination=SORTING_BINS[1]),
        Package(package_id=3, destination=SORTING_BINS[2]),
        Package(package_id=4, destination=SORTING_BINS[0]),
    ]
    robots = [
        Robot(robot_id=101, start_location=(2, 7)),
        Robot(robot_id=102, start_location=(2, 8)),
    ]

    fig, ax = setup_plot()

    print("--- Running Simulation (Autonomous Mode) ---")

    for time_step in range(100):
        print(f"\n--- Time Step {time_step} ---")

        # Update each robot
        for robot in robots:
            update_robot_state(robot, packages)

        update_plot(fig, ax, robots, packages)

        # Check if all packages are sorted
        if all(p.status == "sorted" for p in packages):
            print("\n✅ All packages sorted! Simulation complete.")
            break

    print("Simulation finished. The plot will close automatically.")
    plt.close("all")


# --- Program Entry Point ---
if __name__ == "__main__":
    run_simulation()
