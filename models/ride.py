class Ride:

    def __init__(self, ride_id, user, captain, distance):

        self.ride_id = ride_id
        self.user = user
        self.captain = captain
        self.distance = distance

        self.__status = "BOOKED"

    @property
    def status(self):
        return self.__status

    def accept_ride(self):

        if self.__status != "BOOKED":
            raise ValueError("Ride cannot be accepted")

        self.__status = "ACCEPTED"

    def start_ride(self):

        if self.__status != "ACCEPTED":
            raise ValueError("Ride must be accepted first")

        self.__status = "IN_PROGRESS"

        print("Ride started")

    def complete_ride(self):

        if self.__status != "IN_PROGRESS":
            raise ValueError("Ride is not in progress")

        self.__status = "COMPLETED"

        self.captain.complete_ride()

        print("Ride completed")