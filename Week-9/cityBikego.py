
customerListMonthOne = [
    "Ali", "Ben", "Ali", "Dana", "Cara", "Ben"
]
customerListMonthTwo = [
    "Ali", "Ella", "Ben", "Frank", "Cara", "Ben"
]
bookingData = [
    ("Ali", "StationA", "Weekday", 2),
    ("Ben", "StationB", "Weekend", 1),
    ("Ali", "StationA", "Weekday", 3),
    ("Cara", "StationC", "Weekday", 2),
    ("Ella", "StationB", "Weekend", 2)
]

loyalCustomers = {"Ali", "Cara"}
monthOne = set(customerListMonthOne)
monthTwo = set(customerListMonthTwo)
allCustomers = monthOne.union(monthTwo)
regularCustomers = monthOne.intersection(monthTwo)
newCustomers = monthTwo.difference(monthOne)
inactiveCustomers = monthOne.difference(monthTwo)
loyaltyCheck = loyalCustomers.issubset(monthTwo)
customerCheck = allCustomers.issuperset(monthTwo)
activityCheck = newCustomers.isdisjoint(inactiveCustomers)
eligibleCustomers = loyalCustomers.intersection(monthTwo)
customerList = sorted(allCustomers)
customerTuple = tuple(customerList)
uniqueBookings = set(bookingData)
cleanBookings = sorted(uniqueBookings)
firstBooking = bookingData[0]
firstCustomer = firstBooking[0]
firstStation = firstBooking[1]
firstDuration = firstBooking[3]
customerId, stationName, dayType, durationHours = firstBooking
bookingDetails = firstBooking[:2]
bookingLength = len(firstBooking)
customerOccurrence = firstBooking.count("Ali")
stationPosition = firstBooking.index("StationA")
extendedBooking = firstBooking + ("Completed",)
# Dictionaries for station and customer statistics
stationBookings = {}
stationCustomers = {}
customerHours = {}
customerRides = {}
for customerId, stationName, dayType, durationHours in cleanBookings:
    stationBookings[stationName] = (
        stationBookings.get(stationName, 0) + 1
    )
    stationCustomers.setdefault(stationName, set()).add(customerId)
    customerHours[customerId] = (
        customerHours.get(customerId, 0) + durationHours
    )
    customerRides[customerId] = (
        customerRides.get(customerId, 0) + 1
    )
highestBookings = max(stationBookings.values(), default=0)
busiestStations = [
    station for station, count in stationBookings.items()
    if count == highestBookings
]
temporaryHours = customerHours.copy()
temporaryHours.update({"TestCustomer": 0})
removedCustomer = temporaryHours.pop("TestCustomer")
removedItem = temporaryHours.popitem()
temporaryHours.clear()
monthlyRideTotals = dict.fromkeys(sorted(monthTwo), 0)
monthlyRideTotals.update(customerRides)
customerNames = list(customerHours.keys())
cyclingHours = list(customerHours.values())
customerRecords = list(customerHours.items())
customerHourPairs = set(customerHours.items())
convertedHours = dict(customerHourPairs)
print("=" * 50)
print("CITYBIKEGO DATA ANALYTICS REPORT")
print("=" * 50)
print("\nCUSTOMER ANALYSIS")
print("Previous month unique customers:", len(monthOne))
print("Current month unique customers:", len(monthTwo))
print("Total unique customers:", len(allCustomers))
print("Regular customers:", ", ".join(sorted(regularCustomers)))
print("New customers:", ", ".join(sorted(newCustomers)))
print("Inactive customers:", ", ".join(sorted(inactiveCustomers)))
print("Loyalty eligible customers:", ", ".join(sorted(eligibleCustomers)))
print("\nBOOKING ANALYSIS")
print("Original booking records:", len(bookingData))
print("Unique booking records:", len(cleanBookings))
print("Duplicate records removed:", len(bookingData) - len(cleanBookings))
print("\nTUPLE OPERATIONS")
print("First booking:", firstBooking)
print("First customer:", firstCustomer)
print("First station:", firstStation)
print("First duration:", firstDuration)
print("Booking details:", bookingDetails)
print("Tuple length:", bookingLength)
print("Customer occurrence:", customerOccurrence)
print("Station position:", stationPosition)
print("Extended booking:", extendedBooking)
print("\nSTATION ACTIVITY")
for station in sorted(stationBookings):
    print(
        f"{station}: {stationBookings[station]} bookings, "
        f"{len(stationCustomers[station])} unique customers"
    )
print("Busiest stations:", ", ".join(sorted(busiestStations)))
print("Highest bookings:", highestBookings)
print("\nCUSTOMER CYCLING HOURS")
for customer in sorted(monthTwo):
    print(
        f"{customer}: {customerHours.get(customer, 0)} hours, "
        f"{monthlyRideTotals.get(customer, 0)} rides"
    )
print("Total cycling hours:", sum(customerHours.values()))
print("\nSET VALIDATION")
print("Loyal customers are active:", loyaltyCheck)
print("All customers include current customers:", customerCheck)
print("New and inactive customers are separate:", activityCheck)
print("\nDICTIONARY METHODS")
print("Removed customer value:", removedCustomer)
print("Removed dictionary item:", removedItem)
print("Cleared temporary dictionary:", temporaryHours)
print("\nDATA STRUCTURE CONVERSIONS")
print("Customer list:", customerList)
print("Customer tuple:", customerTuple)
print("Dictionary keys:", customerNames)
print("Dictionary values:", cyclingHours)
print("Dictionary items:", customerRecords)
print("Converted dictionary:", convertedHours)
print("\n" + "=" * 50)
print("END OF REPORT")
print("=" * 50)