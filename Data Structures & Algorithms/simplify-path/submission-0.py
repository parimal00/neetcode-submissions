class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        splitted_path = path.split("/")

        for p in splitted_path:
            if stack and p == "..":
                stack.pop()
            elif p and p!="." and p!="..":
                stack.append(p)
        
        return "/"+"/".join(stack)