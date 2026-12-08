class User:

    def __init__(self, user_id, name, phone):
        self.user_id = user_id
        self.name = name
        self.phone = phone

    def request_ride(self, pickup, drop, distance):
        print(f"\n{self.name} requested a ride")
        print(f"Pickup: {pickup}")
        print(f"Drop: {drop}")
        print(f"Distance: {distance} km")