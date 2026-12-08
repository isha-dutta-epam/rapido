from models.user import User
from models.vehicle import Bike, Auto
from models.captain import Captain
from services.booking_service import BookingService


def main():

    # Create User
    user1 = User(1, "Isha", "9876543210")

    # Create Vehicles
    bike1 = Bike("WB01AB1234")
    auto1 = Auto("WB02CD5678")

    # Create Captains
    captain1 = Captain(101, "Rahul", bike1)
    captain2 = Captain(102, "Amit", auto1)

    # Create Booking Service
    booking_service = BookingService()

    print("\n===== RAPIDO RIDE BOOKING SYSTEM =====")

    # Request a ride
    user1.request_ride(
        "Salt Lake",
        "Sector V",
        10
    )

    # Book a bike ride
    ride1 = booking_service.book_ride(
        user1,
        captain1,
        "Salt Lake",
        "Sector V",
        10
    )

    # Start ride
    ride1.start_ride()

    # Complete ride
    ride1.complete_ride()

    print("\n===== FINAL STATUS =====")

    print("Ride Status:", ride1.status)
    print("Captain Available:", captain1.available)

    # Test Auto booking
    print("\n===== AUTO BOOKING =====")

    ride2 = booking_service.book_ride(
        user1,
        captain2,
        "Sector V",
        "New Town",
        5
    )

    ride2.start_ride()
    ride2.complete_ride()


if __name__ == "__main__":
    main()