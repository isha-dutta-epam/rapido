from models.ride import Ride


class BookingService:

    def __init__(self):

        self.rides = []
        self.ride_counter = 1

    def book_ride(self, user, captain, pickup, drop, distance):

        if distance <= 0:
            raise ValueError("Distance must be positive")

        if not captain.available:
            raise ValueError("Captain is not available")

        # Captain accepts ride
        captain.accept_ride()

        # Calculate fare using polymorphism
        fare = captain.vehicle.calculate_fare(distance)

        # Create ride
        ride = Ride(
            self.ride_counter,
            user,
            captain,
            distance
        )

        # Update ride status
        ride.accept_ride()

        self.rides.append(ride)

        self.ride_counter += 1

        print("\n========== RIDE DETAILS ==========")

        print(f"Ride ID: {ride.ride_id}")
        print(f"User: {user.name}")
        print(f"Captain: {captain.name}")
        print(f"Vehicle: {type(captain.vehicle).__name__}")
        print(f"Vehicle Number: {captain.vehicle.vehicle_number}")
        print(f"Pickup: {pickup}")
        print(f"Drop: {drop}")
        print(f"Distance: {distance} km")
        print(f"Fare: Rs. {fare}")
        print(f"Status: {ride.status}")

        return ride