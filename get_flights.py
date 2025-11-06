from get_dates import *
from fast_flights import *


list_of_dates_by_the_limit = get_all_dates_to_date_limit()
# list_of_dates_by_the_limit = ["2025-11-01","2025-11-02","2026-01-25"]
list_of_airports = ["FOR","REC"]
list_of_seats = ["economy"]

print("FROM FORTALEZA TO RECIFE")
the_lowest_price = float('inf')
the_best_flight = [1]
for date_of_trip in list_of_dates_by_the_limit:
    result: Result = get_flights(
        flight_data=[FlightData(date=date_of_trip, from_airport="FOR", to_airport="REC")],
        trip="one-way",
        seat="economy",
        passengers=Passengers(adults=1, children=0, infants_in_seat=0, infants_on_lap=0),
        fetch_mode="fallback"            
    )
    for flight in result.flights:
        if len(flight.price[2:]) != 0:
            if float(flight.price[2:]) < the_lowest_price:
                the_best_flight[0] = flight
                the_lowest_price =  float(flight.price[2:])
print(the_best_flight)

print("FROM RECIFE TO FORTALEZA")
the_lowest_price = float('inf')
the_best_flight = [1]
for date_of_trip in list_of_dates_by_the_limit:
    result: Result = get_flights(
        flight_data=[FlightData(date=date_of_trip, from_airport="REC", to_airport="FOR")],
        trip="one-way",
        seat="economy",
        passengers=Passengers(adults=1, children=0, infants_in_seat=0, infants_on_lap=0),
        fetch_mode="fallback"            
    )
    for flight in result.flights:
        if len(flight.price[2:]) != 0:
            if float(flight.price[2:]) < the_lowest_price:
                the_best_flight[0] = flight
                the_lowest_price =  float(flight.price[2:])
print(the_best_flight)