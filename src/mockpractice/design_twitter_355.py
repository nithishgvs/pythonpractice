import heapq
from collections import defaultdict


class Twitter:

    def __init__(self):
        self.posts = defaultdict(list)
        self.following = defaultdict(set)
        self.timestamp = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.timestamp += 1
        self.posts[userId].append((self.timestamp, tweetId))

    def getNewsFeed(self, userId: int) -> list[int]:
        tweets = self.posts.get(userId, []).copy()
        for followee_id in self.following[userId]:
            tweets.extend(self.posts.get(followee_id, []))

        heap = []
        for timestamp, tweet_id in tweets:
            heapq.heappush(heap, (-timestamp, tweet_id))

        result = []
        while heap and len(result) < 10:
            _, tweet_id = heapq.heappop(heap)
            result.append(tweet_id)
        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)


# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)

def test():
    Twitter
    twitter = Twitter();
    twitter.postTweet(1, 5)  # User 1 posts a new tweet (id = 5).
    twitter.getNewsFeed(1)  # User 1's news feed should return a list with 1 tweet id -> [5]. return [5]
    twitter.follow(1, 2)  # User1 followsuser 2.
    twitter.postTweet(2, 6)  # User 2 posts a new tweet (id = 6).
    twitter.getNewsFeed(
        1)  # User 1's news feed should return a list with 2 tweet ids -> [6, 5]. Tweet id 6 should precede tweet id 5 because it is posted after tweet id 5.
    twitter.unfollow(1, 2)  # User 1 unfollows user 2.
    twitter.getNewsFeed(
        1)  # User 1's news feed should return a list with 1 tweet id -> [5], since user 1 is no longer following user 2.
