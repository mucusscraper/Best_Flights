from fast_flights import *

"""
result: Result = get_flights(
    flight_data=[
        FlightData(date="2025-01-01", from_airport="TPE", to_airport="MYJ")
    ],
    trip="one-way",
    seat="economy",
    passengers=Passengers(adults=2, children=1, infants_in_seat=0, infants_on_lap=0),
    fetch_mode="fallback",
)

print(result)

# The price is currently... low/typical/high
print("The price is currently", result.current_price)
"""
"""
data = FlightData(
	date="2025-11-01",
	from_airport="FOR",
	to_airport="REC",
	max_stops=2
)
"""
"""
filter: TFSData = create_filter(
	flight_data=[data],
	trip="one-way",
	seat="economy",
	passengers=Passengers(adults=1,children=0,infants_in_seat=0,infants_on_lap=0),
)
"""
"""
result: Result = get_flights(
	flight_data=[FlightData(date="2026-01-01", from_airport="REC", to_airport="FOR")],
	trip="one-way",
	seat="economy",
	passengers=Passengers(adults=1, children=0, infants_in_seat=0, infants_on_lap=0),
	fetch_mode="fallback"
)
print(result)
# resultado =get_flights_from_filter(filter)
# for value in resultado:
#	print(value)
print(type(result))
print(result.flights[0])
print(result.flights[0].price[2:])
print(type(result.flights[0].price[2:]))
"""

from get_dates import *
from fast_flights import *


# list_of_dates_by_one_year = get_all_dates_to_2026_by_the_actual_day()
list_of_dates_by_one_year = ["2025-11-01","2025-11-02"]
list_of_airports = ["FOR","REC"]
list_of_seats = ["economy"]
print("FROM FORTALEZA TO RECIFE")
the_lowest_price = float('inf')
the_best_flight = [1]
for seat in list_of_seats:
	for date_of_trip in list_of_dates_by_one_year:
		#print(seat,date_of_trip)
		result: Result = get_flights(
			flight_data=[FlightData(date=date_of_trip, from_airport="FOR", to_airport="REC")],
			trip="one-way",
			seat="economy",
			passengers=Passengers(adults=1, children=0, infants_in_seat=0, infants_on_lap=0),
			fetch_mode="fallback"
		)
