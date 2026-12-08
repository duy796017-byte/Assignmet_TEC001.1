class Elevator:
    def __init__(self, bottom, top):
        self.bottom = bottom
        self.top = top
        self.current_floor = bottom
    def floor_up(self):
        if self.current_floor < self.top:
            self.current_floor += 1
            print("Current floor:", self.current_floor)
    def floor_down(self):
        if self.current_floor > self.bottom:
            self.current_floor -= 1
            print("Current floor:", self.current_floor)
    def go_to_floor(self, target):
        if target < self.bottom or target > self.top:
            print("Invalid floor!")
            return
        while self.current_floor < target:
            self.floor_up()
        while self.current_floor > target:
            self.floor_down()
class Building:
    def __init__(self, bottom, top, number_of_elevators):
        self.bottom = bottom
        self.top = top
        self.elevators = []
        for i in range(number_of_elevators):
            elevator = Elevator(bottom, top)
            self.elevators.append(elevator)
    def run_elevator(self, elevator_number, destination_floor):
        if elevator_number < 0 or elevator_number >= len(self.elevators):
            print("Invalid elevator number!")
            return

        self.elevators[elevator_number].go_to_floor(destination_floor)
building = Building(1, 10, 3)
building.run_elevator(0, 5)
building.run_elevator(1, 8)
building.run_elevator(2, 3)
print("Going back to bottom floor:")
building.run_elevator(0, 1)
building.run_elevator(1, 1)
building.run_elevator(2, 1)
