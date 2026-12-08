class Captain:

    def __init__(self, captain_id, name, vehicle):
        self.captain_id = captain_id
        self.name = name
        self.vehicle = vehicle
        self.__available = True

    # Encapsulation
    @property
    def available(self):
        return self.__available

    def accept_ride(self):

        if not self.__available:
            raise ValueError("Captain is not available")

        self.__available = False

        print(f"\n{self.name} accepted the ride")

    def complete_ride(self):

        self.__available = True

        print(f"{self.name} is available again")