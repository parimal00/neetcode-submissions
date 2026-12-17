class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack=[]
        result_temperatures = [0] * len(temperatures)

        for i, t in enumerate(temperatures):
            while stack and t > temperatures[stack[-1]]:
                top = stack.pop()
                result_temperatures[top] = i -top

            else:
                stack.append(i)
        
        return result_temperatures