class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = [(position[i], speed[i]) for i in range(len(speed))]
        cars.sort()
        fleets = []
        fleet = [cars.pop()]
        while cars:
            # print(fleets)
            if (target - fleet[0][0]) / fleet[0][1] < (target - cars[-1][0]) / cars[-1][1]:
                fleets.append(fleet.copy())
                fleet = [cars.pop()]
            else:
                fleet.append(cars.pop())
        if fleet:
            fleets.append(fleet)

        return len(fleets)

