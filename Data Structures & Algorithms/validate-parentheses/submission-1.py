class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {
            ")": "(",
            "}": "{",
            "]": "["
        }

        for br in s:

            if br in '{([':
                stack.append(br)

            else:
                if not stack or stack[-1] != pairs[br]:
                    return False
                stack.pop()

        return len(stack) == 0

