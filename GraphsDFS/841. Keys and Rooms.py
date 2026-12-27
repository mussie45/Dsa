class Solution(object):
    def canVisitAllRooms(self, rooms):
        """
        :type rooms: List[List[int]]
        :rtype: bool
        """
        stack = [0]
        seen = {0}
        while stack:
            idx = stack.pop()
            for i in rooms[idx]:
                if i not in seen:
                    stack.append(i)
                    seen.add(i)
        for i in range(len(rooms)):
            if i not in seen:
                return False
        return True
