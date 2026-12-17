class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack=[]

        for a in asteroids:
            while stack and stack[-1] > 0:
                if a < 0:
                    if abs(a) == stack[-1]:
                        stack.pop()
                        break
                    
                    elif abs(a) > stack[-1]:
                        stack.pop()
                        continue
                    elif abs(a) < stack[-1]:
                        break
                else:
                    stack.append(a)
                    break
            else:
                stack.append(a)

        return stack