class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        position_speed = []

        total_fleet=0

        for i in range(len(position)):
            position_speed.append((position[i], speed[i]))

        position_speed.sort(key=lambda x: x[0], reverse=True)
        max_time=0

        for position, speed in position_speed:
            time = (target - position)/speed

            if time > max_time:
                max_time = time
                total_fleet+=1

        return total_fleet
            