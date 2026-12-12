from collections import deque


class HitCounter:

    def __init__(self):
        self.queue = deque()

    def hit(self, timestamp: int) -> None:
        self.queue.append(timestamp)

    def getHits(self, timestamp: int) -> int:
        while self.queue and timestamp - self.queue[0] >= 300:
            self.queue.popleft()

        return len(self.queue)

    # Your HitCounter object will be instantiated and called as such:


# obj = HitCounter()
# obj.hit(timestamp)
# param_2 = obj.getHits(timestamp)


def test():
    obj = HitCounter()
    obj.hit(2)
    obj.hit(3)
    obj.hit(4)
    print(obj.getHits(300))
    print(obj.getHits(301))
    print(obj.getHits(302))
    print(obj.getHits(304))
    obj.hit(501)
    print(obj.getHits(600))
