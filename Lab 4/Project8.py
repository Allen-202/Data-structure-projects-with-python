class SocialNetwork:
    def __init__(self):
        self.network = {}

    # Create an account
    def create_account(self, username):
        if username not in self.network:
            self.network[username] = set()
            return True
        return False

    # Add a friend
    def add_friend(self, user1, user2):
        if user1 not in self.network or user2 not in self.network or user1 == user2:
            return False
        self.network[user1].add(user2)
        self.network[user2].add(user1)
        return True

    # Remove a friend
    def remove_friend(self, user1, user2):
        if user1 not in self.network or user2 not in self.network:
            return False
        self.network[user1].discard(user2)
        self.network[user2].discard(user1)
        return True

    # View friends
    def view_friends(self, user):
        if user not in self.network:
            return set()
        return self.network[user]

    # Check whether two people are friends
    def are_friends(self, user1, user2):
        if user1 not in self.network or user2 not in self.network:
            return False
        return user2 in self.network[user1]

    # Find common friends
    def common_friends(self, user1, user2):
        if user1 not in self.network or user2 not in self.network:
            return set()
        return self.network[user1] & self.network[user2]


sn = SocialNetwork()
sn.create_account("Willie")
sn.create_account("Solo")
sn.create_account("Gakenge")
sn.create_account("Paul")

sn.add_friend("Willie", "Solo")
sn.add_friend("Willie", "Peter")
sn.add_friend("Willie", "Paul")
sn.add_friend("Solo", "Peter")

print("Willie's friends:", sn.view_friends("Willie"))
print("Are Willie and Solo friends?", sn.are_friends("Willie", "Solo"))
print("Common friends between Willie and Solo:", sn.common_friends("Willie", "Solo"))

sn.remove_friend("Willie", "Paul")
print("Willie's friends after removing Paul:", sn.view_friends("Willie"))