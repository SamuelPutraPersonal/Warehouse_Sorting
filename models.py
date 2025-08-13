# models.py


# A blueprint for a Package
class Package:
    def __init__(self, package_id, destination):
        self.package_id = package_id
        self.destination = destination  # The coordinate of the sorting bin
        self.location = None  # Current location, will be updated by the robot
        self.status = "unassigned"  # 'unassigned', 'assigned', 'sorted'

    def __repr__(self):
        return f"Package({self.package_id}, dest={self.destination})"


# A blueprint for a Robot
class Robot:
    def __init__(self, robot_id, start_location):
        self.robot_id = robot_id
        self.location = start_location
        self.current_task = None  # The Package object it's currently handling
        self.status = "idle"  # 'idle', 'moving_to_pickup', 'moving_to_sort'
        self.path = []  # A list of coordinates to follow

    def __repr__(self):
        return f"Robot({self.robot_id}, loc={self.location}, status={self.status})"
