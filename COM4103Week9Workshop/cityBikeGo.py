# COMPLETE IMPLEMENTATION - ALL SIX PHASES


# PHASE 1: PROJECT SETUP AND STARTER DATA

customerListMonthOne = [
    "Ali", "Ben", "Ali",
    "Dana", "Cara", "Ben"
]

customerListMonthTwo = [
    "Ali", "Ella", "Ben",
    "Frank", "Cara", "Ben"
]

# Booking format:
# (customerId, stationName, dayType, durationHours)

bookingData = [
    ("Ali", "StationA", "Weekday", 2),
    ("Ben", "StationB", "Weekend", 1),
    ("Ali", "StationA", "Weekday", 3),
    ("Cara", "StationC", "Weekday", 2),
    ("Ella", "StationB", "Weekend", 2)
]

loyalCustomers = {"Ali", "Cara"}


# Display section heading
def displaySection(heading):

    print("\n" + "=" * 70)
    print(heading.center(70))
    print("=" * 70)


# Display main heading
def displayHeader():

    displaySection("CITYBIKEGO DATA ANALYTICS SYSTEM")

    print("Module: COM4103 Software Development")
    print("Workshop: Week 9")
    print("Company: CityBikeGo")
    print("Location: Leeds")
    print("Department: Data Analytics")


# Display original starter data
def displayStarterData():

    displaySection("PHASE 1: PROJECT SETUP")

    print("\n===== MONTH ONE CUSTOMERS =====")

    print(customerListMonthOne)

    print(
        "Total customer entries:",
        len(customerListMonthOne)
    )

    print("\n===== MONTH TWO CUSTOMERS =====")

    print(customerListMonthTwo)

    print(
        "Total customer entries:",
        len(customerListMonthTwo)
    )

    print("\n===== ORIGINAL BOOKING RECORDS =====")

    print(
        f"{'Customer':<15}"
        f"{'Station':<15}"
        f"{'Day Type':<15}"
        f"{'Hours':>10}"
    )

    print("-" * 55)

    for booking in bookingData:

        customerId, stationName, dayType, durationHours = booking

        print(
            f"{customerId:<15}"
            f"{stationName:<15}"
            f"{dayType:<15}"
            f"{durationHours:>10}"
        )

    print("\nTotal booking records:", len(bookingData))

    print("\n===== EXISTING LOYAL CUSTOMERS =====")

    print(sorted(loyalCustomers))

    print("Total loyal customers:", len(loyalCustomers))

    print("\n===== DATA STRUCTURE VERIFICATION =====")

    print(
        "Month One data type:",
        type(customerListMonthOne).__name__
    )

    print(
        "Month Two data type:",
        type(customerListMonthTwo).__name__
    )

    print(
        "Booking collection type:",
        type(bookingData).__name__
    )

    print(
        "Individual booking type:",
        type(bookingData[0]).__name__
    )

    print(
        "Loyal customers type:",
        type(loyalCustomers).__name__
    )

# PHASE 2: SETS FOR CUSTOMER ANALYSIS


# Analyse customer activity using sets
def analyseCustomers(monthOne, monthTwo):

    # Remove duplicate customer entries
    customersMonthOne = set(monthOne)

    customersMonthTwo = set(monthTwo)

    # Union
    allCustomers = customersMonthOne.union(
        customersMonthTwo
    )

    # Intersection
    regularCustomers = customersMonthOne.intersection(
        customersMonthTwo
    )

    # Difference
    newCustomers = customersMonthTwo.difference(
        customersMonthOne
    )

    inactiveCustomers = customersMonthOne.difference(
        customersMonthTwo
    )

    # Symmetric difference
    changedCustomers = (
        customersMonthOne.symmetric_difference(
            customersMonthTwo
        )
    )

    return (
        customersMonthOne,
        customersMonthTwo,
        allCustomers,
        regularCustomers,
        newCustomers,
        inactiveCustomers,
        changedCustomers
    )


# Display customer analysis
def displayCustomerAnalysis():

    displaySection("PHASE 2: CUSTOMER SET ANALYSIS")

    (
        customersMonthOne,
        customersMonthTwo,
        allCustomers,
        regularCustomers,
        newCustomers,
        inactiveCustomers,
        changedCustomers
    ) = analyseCustomers(
        customerListMonthOne,
        customerListMonthTwo
    )

    print("\n===== UNIQUE CUSTOMERS =====")

    print("Month One:", sorted(customersMonthOne))

    print(
        "Unique Month One customers:",
        len(customersMonthOne)
    )

    print("Month Two:", sorted(customersMonthTwo))

    print(
        "Unique Month Two customers:",
        len(customersMonthTwo)
    )

    print(
        "Repeated Month One entries:",
        len(customerListMonthOne) - len(customersMonthOne)
    )

    print(
        "Repeated Month Two entries:",
        len(customerListMonthTwo) - len(customersMonthTwo)
    )

    # Union
    print("\n===== SET UNION =====")

    print("All customers:", sorted(allCustomers))

    print(
        "Total unique customers:",
        len(allCustomers)
    )

    # Intersection
    print("\n===== SET INTERSECTION =====")

    print(
        "Regular customers:",
        sorted(regularCustomers)
    )

    print(
        "Total regular customers:",
        len(regularCustomers)
    )

    # Difference
    print("\n===== SET DIFFERENCE =====")

    print(
        "New customers:",
        sorted(newCustomers)
    )

    print(
        "Total new customers:",
        len(newCustomers)
    )

    print(
        "Inactive customers:",
        sorted(inactiveCustomers)
    )

    print(
        "Total inactive customers:",
        len(inactiveCustomers)
    )

    # Symmetric difference
    print("\n===== SYMMETRIC DIFFERENCE =====")

    print(
        "Customers appearing in only one month:",
        sorted(changedCustomers)
    )

    # Subset
    print("\n===== SUBSET VERIFICATION =====")

    print(
        "Are loyal customers a subset of regular customers?",
        loyalCustomers.issubset(regularCustomers)
    )

    # Superset
    print("\n===== SUPERSET VERIFICATION =====")

    print(
        "Does Month Two contain all loyal customers?",
        customersMonthTwo.issuperset(loyalCustomers)
    )

    # Disjoint
    print("\n===== DISJOINT VERIFICATION =====")

    print(
        "Are new and inactive customers disjoint?",
        newCustomers.isdisjoint(inactiveCustomers)
    )

    print(
        "Are regular and new customers disjoint?",
        regularCustomers.isdisjoint(newCustomers)
    )

    # Loyalty analysis
    print("\n===== LOYALTY ANALYSIS =====")

    activeLoyalCustomers = loyalCustomers.intersection(
        customersMonthTwo
    )

    potentialLoyalCustomers = regularCustomers.difference(
        loyalCustomers
    )

    print(
        "Existing loyal customers:",
        sorted(loyalCustomers)
    )

    print(
        "Active loyal customers:",
        sorted(activeLoyalCustomers)
    )

    print(
        "Potential new loyal customers:",
        sorted(potentialLoyalCustomers)
    )

    # Data conversions
    print("\n===== SET CONVERSIONS =====")

    convertedSet = set(customerListMonthTwo)

    convertedList = sorted(regularCustomers)

    convertedTuple = tuple(sorted(newCustomers))

    print("List to set:", sorted(convertedSet))

    print("Set to list:", convertedList)

    print("Set to tuple:", convertedTuple)

    print(
        "Converted list type:",
        type(convertedList).__name__
    )

    print(
        "Converted tuple type:",
        type(convertedTuple).__name__
    )

    # Customer statistics
    print("\n===== CUSTOMER STATISTICS =====")

    retentionRate = (
        len(regularCustomers)
        / len(customersMonthOne) * 100
        if customersMonthOne else 0
    )

    newCustomerRate = (
        len(newCustomers)
        / len(customersMonthTwo) * 100
        if customersMonthTwo else 0
    )

    growthRate = (
        (
            len(customersMonthTwo)
            - len(customersMonthOne)
        ) / len(customersMonthOne) * 100
        if customersMonthOne else None
    )

    print(
        f"Customer retention rate: {retentionRate:.2f}%"
    )

    print(
        f"New customer percentage: {newCustomerRate:.2f}%"
    )

    if growthRate is None:

        print("Monthly customer growth: N/A")

    else:

        print(
            f"Monthly customer growth: {growthRate:.2f}%"
        )


# PHASE 3: TUPLES FOR BOOKING RECORDS

# Remove exact duplicate booking tuples
def removeDuplicateBookings(records):

    seenBookings = set()

    uniqueBookings = []

    for booking in records:

        if booking not in seenBookings:

            seenBookings.add(booking)

            uniqueBookings.append(booking)

    return uniqueBookings


# Find bookings for a particular customer
def findCustomerBookings(records, customerName):

    return [
        booking
        for booking in records
        if booking[0] == customerName
    ]


# Find bookings for a particular station
def findStationBookings(records, station):

    return [
        booking
        for booking in records
        if booking[1] == station
    ]


# Calculate total booking duration
def calculateBookingHours(records):

    return sum(
        booking[3]
        for booking in records
    )


# Display tuple analysis
def displayTupleAnalysis():

    displaySection("PHASE 3: TUPLE BOOKING ANALYSIS")

    firstBooking = bookingData[0]

    print("\n===== TUPLE CREATION =====")

    print("First booking:", firstBooking)

    print("Data type:", type(firstBooking).__name__)

    print("Number of elements:", len(firstBooking))

    # Positive indexing
    print("\n===== POSITIVE INDEXING =====")

    print("Customer ID:", firstBooking[0])

    print("Station name:", firstBooking[1])

    print("Day type:", firstBooking[2])

    print("Duration:", firstBooking[3], "hours")

    # Negative indexing
    print("\n===== NEGATIVE INDEXING =====")

    print("Last element:", firstBooking[-1])

    print("Second last element:", firstBooking[-2])

    # Tuple unpacking
    print("\n===== TUPLE UNPACKING =====")

    customerId, stationName, dayType, durationHours = (
        firstBooking
    )

    print("Customer:", customerId)

    print("Station:", stationName)

    print("Day type:", dayType)

    print("Duration:", durationHours)

    # Tuple slicing
    print("\n===== TUPLE SLICING =====")

    print("First two elements:", firstBooking[:2])

    print("Last two elements:", firstBooking[2:])

    print("Reversed tuple:", firstBooking[::-1])

    # Tuple methods
    print("\n===== TUPLE METHODS =====")

    print(
        "Occurrences of Ali:",
        firstBooking.count("Ali")
    )

    print(
        "Index of StationA:",
        firstBooking.index("StationA")
    )

    # Membership
    print("\n===== TUPLE MEMBERSHIP =====")

    print("Is Ali present?", "Ali" in firstBooking)

    print("Is Frank present?", "Frank" in firstBooking)

    # Concatenation
    print("\n===== TUPLE CONCATENATION =====")

    extendedBooking = firstBooking + ("Completed",)

    print("Extended booking:", extendedBooking)

    print("Original booking:", firstBooking)

    # Repetition
    print("\n===== TUPLE REPETITION =====")

    repeatedTuple = ("Weekday",) * 3

    print("Repeated tuple:", repeatedTuple)

    # Immutability
    print("\n===== TUPLE IMMUTABILITY =====")

    try:

        firstBooking[0] = "Frank"

    except TypeError:

        print("Tuples cannot be modified directly.")

    print("Original booking:", firstBooking)

    # Convert booking collection into a set
    print("\n===== BOOKING DATA CONVERSIONS =====")

    bookingSet = set(bookingData)

    print("List of tuples converted into a set:")

    for booking in sorted(bookingSet):

        print(booking)

    # Set to list
    bookingList = sorted(bookingSet)

    print("\nSet to list:", bookingList)

    print(
        "Converted list type:",
        type(bookingList).__name__
    )

    # Set to tuple
    bookingTuple = tuple(sorted(bookingSet))

    print("\nSet to tuple:", bookingTuple)

    print(
        "Converted tuple type:",
        type(bookingTuple).__name__
    )

    # Set of key-value tuples to dictionary
    stationPairs = {
        ("StationA", "Leeds"),
        ("StationB", "Leeds"),
        ("StationC", "Leeds")
    }

    stationDictionary = dict(sorted(stationPairs))

    print(
        "\nSet of tuples to dictionary:",
        stationDictionary
    )

    # Duplicate booking analysis
    print("\n===== DUPLICATE BOOKING ANALYSIS =====")

    uniqueBookings = removeDuplicateBookings(
        bookingData
    )

    print("Original bookings:", len(bookingData))

    print("Unique bookings:", len(uniqueBookings))

    print(
        "Exact duplicate bookings:",
        len(bookingData) - len(uniqueBookings)
    )

    # Separate sample containing duplicates
    duplicateSample = bookingData + [
        bookingData[0],
        bookingData[1]
    ]

    cleanedSample = removeDuplicateBookings(
        duplicateSample
    )

    print("\nDuplicate removal demonstration:")

    print("Sample records:", len(duplicateSample))

    print("Cleaned records:", len(cleanedSample))

    print(
        "Duplicates removed:",
        len(duplicateSample) - len(cleanedSample)
    )

    # Customer search
    print("\n===== CUSTOMER BOOKING SEARCH =====")

    aliBookings = findCustomerBookings(
        bookingData,
        "Ali"
    )

    for booking in aliBookings:

        print(booking)

    print("Ali's total bookings:", len(aliBookings))

    print(
        "Ali's cycling hours:",
        calculateBookingHours(aliBookings)
    )

    # Station search
    print("\n===== STATION BOOKING SEARCH =====")

    stationBookings = findStationBookings(
        bookingData,
        "StationA"
    )

    for booking in stationBookings:

        print(booking)

    print(
        "StationA bookings:",
        len(stationBookings)
    )

    print(
        "StationA cycling hours:",
        calculateBookingHours(stationBookings)
    )

    # Day type analysis
    print("\n===== DAY TYPE ANALYSIS =====")

    weekdayBookings = [
        booking
        for booking in bookingData
        if booking[2] == "Weekday"
    ]

    weekendBookings = [
        booking
        for booking in bookingData
        if booking[2] == "Weekend"
    ]

    print("Weekday bookings:", len(weekdayBookings))

    print("Weekend bookings:", len(weekendBookings))

    print(
        "Weekday cycling hours:",
        calculateBookingHours(weekdayBookings)
    )

    print(
        "Weekend cycling hours:",
        calculateBookingHours(weekendBookings)
    )

    # Duration statistics
    print("\n===== BOOKING DURATION STATISTICS =====")

    durations = tuple(
        booking[3]
        for booking in bookingData
    )

    print("Duration tuple:", durations)

    print("Total cycling hours:", sum(durations))

    print(
        "Longest booking:",
        max(durations) if durations else 0,
        "hours"
    )

    print(
        "Shortest booking:",
        min(durations) if durations else 0,
        "hours"
    )

    averageDuration = (
        sum(durations) / len(durations)
        if durations else 0
    )

    print(
        f"Average booking duration: {averageDuration:.2f} hours"
    )

# PHASE 4: DICTIONARIES FOR AGGREGATION


# Calculate total cycling hours per customer
def calculateCustomerHours(records):

    customerHours = {}

    for booking in records:

        customerId, stationName, dayType, durationHours = booking

        customerHours[customerId] = (
            customerHours.get(customerId, 0)
            + durationHours
        )

    return customerHours


# Calculate ride counts per customer
def calculateCustomerRides(records):

    customerRides = {}

    for booking in records:

        customerId = booking[0]

        customerRides.setdefault(customerId, 0)

        customerRides[customerId] += 1

    return customerRides


# Calculate station statistics
def calculateStationStatistics(records):

    stationStatistics = {}

    for booking in records:

        customerId, stationName, dayType, durationHours = booking

        stationStatistics.setdefault(
            stationName,
            {
                "bookings": 0,
                "customers": set(),
                "hours": 0
            }
        )

        stationStatistics[stationName]["bookings"] += 1

        stationStatistics[stationName]["customers"].add(
            customerId
        )

        stationStatistics[stationName]["hours"] += (
            durationHours
        )

    return stationStatistics


# Identify the busiest stations
def findBusiestStations(stationStatistics):

    if not stationStatistics:

        return [], 0

    highestBookings = max(
        details["bookings"]
        for details in stationStatistics.values()
    )

    busiestStations = [
        station
        for station, details in stationStatistics.items()
        if details["bookings"] == highestBookings
    ]

    return sorted(busiestStations), highestBookings


# Calculate average customer ride duration
def calculateCustomerAverage(customerHours, customerRides):

    customerAverage = {}

    for customer, hours in customerHours.items():

        rides = customerRides.get(customer, 0)

        customerAverage[customer] = (
            hours / rides if rides else 0
        )

    return customerAverage


# Demonstrate all eleven dictionary methods
def demonstrateDictionaryMethods(customerHours):

    print("\n===== ALL 11 DICTIONARY METHODS =====")

    # Method 1: get()
    print("\n1. GET METHOD")

    print(
        "Ali's cycling hours:",
        customerHours.get("Ali", 0)
    )

    print(
        "Frank's recorded cycling hours:",
        customerHours.get("Frank", 0)
    )

    # Method 2: setdefault()
    print("\n2. SETDEFAULT METHOD")

    workingDictionary = customerHours.copy()

    workingDictionary.setdefault("Frank", 0)

    print("After adding Frank:", workingDictionary)

    # Method 3: update()
    print("\n3. UPDATE METHOD")

    workingDictionary.update({
        "Frank": 3,
        "Dana": 2
    })

    print(
        "Updated demonstration dictionary:",
        workingDictionary
    )

    # Method 4: pop()
    print("\n4. POP METHOD")

    removedHours = workingDictionary.pop(
        "Frank",
        0
    )

    print("Removed Frank's hours:", removedHours)

    print("Remaining dictionary:", workingDictionary)

    # Method 5: popitem()
    print("\n5. POPITEM METHOD")

    removedItem = workingDictionary.popitem()

    print("Last removed item:", removedItem)

    print("Remaining dictionary:", workingDictionary)

    # Method 6: clear()
    print("\n6. CLEAR METHOD")

    temporaryDictionary = workingDictionary.copy()

    temporaryDictionary.clear()

    print("Cleared dictionary:", temporaryDictionary)

    # Method 7: keys()
    print("\n7. KEYS METHOD")

    print(
        "Customer keys:",
        list(customerHours.keys())
    )

    # Method 8: values()
    print("\n8. VALUES METHOD")

    print(
        "Cycling hours:",
        list(customerHours.values())
    )

    # Method 9: items()
    print("\n9. ITEMS METHOD")

    print(
        "Customer and hours pairs:",
        list(customerHours.items())
    )

    # Method 10: copy()
    print("\n10. COPY METHOD")

    copiedDictionary = customerHours.copy()

    copiedDictionary["Ali"] = 100

    print("Original dictionary:", customerHours)

    print("Modified copy:", copiedDictionary)

    # Method 11: fromkeys()
    print("\n11. FROMKEYS METHOD")

    allCustomers = set(customerListMonthOne).union(
        set(customerListMonthTwo)
    )

    initialHours = dict.fromkeys(
        sorted(allCustomers),
        0
    )

    print("Initial customer hours:", initialHours)

    # Dictionary conversions
    print("\n===== DICTIONARY CONVERSIONS =====")

    customerKeyList = list(customerHours.keys())

    customerKeySet = set(customerHours.keys())

    customerValueList = list(customerHours.values())

    customerValueSet = set(customerHours.values())

    customerItemList = list(customerHours.items())

    customerItemSet = set(customerHours.items())

    print("Keys to list:", customerKeyList)

    print("Keys to set:", sorted(customerKeySet))

    print("Values to list:", customerValueList)

    print("Values to set:", sorted(customerValueSet))

    print("Items to list:", customerItemList)

    print("Items to set:", sorted(customerItemSet))

    reconstructedDictionary = dict(
        sorted(customerItemSet)
    )

    print(
        "Set of tuples to dictionary:",
        reconstructedDictionary
    )


# Display customer summary table
def displayCustomerTable(customerHours, customerRides):

    customerAverage = calculateCustomerAverage(
        customerHours,
        customerRides
    )

    print(
        f"{'Customer':<15}"
        f"{'Rides':>10}"
        f"{'Hours':>10}"
        f"{'Average':>12}"
    )

    print("-" * 47)

    for customer in sorted(customerHours):

        print(
            f"{customer:<15}"
            f"{customerRides.get(customer, 0):>10}"
            f"{customerHours[customer]:>10}"
            f"{customerAverage[customer]:>12.2f}"
        )


# Display station summary table
def displayStationTable(stationStatistics):

    print(
        f"{'Station':<18}"
        f"{'Bookings':>12}"
        f"{'Visitors':>12}"
        f"{'Hours':>12}"
    )

    print("-" * 54)

    for station, details in sorted(
        stationStatistics.items()
    ):

        print(
            f"{station:<18}"
            f"{details['bookings']:>12}"
            f"{len(details['customers']):>12}"
            f"{details['hours']:>12}"
        )


# Display dictionary analysis
def displayDictionaryAnalysis():

    displaySection("PHASE 4: DICTIONARY AGGREGATION")

    customerHours = calculateCustomerHours(
        bookingData
    )

    customerRides = calculateCustomerRides(
        bookingData
    )

    customerAverage = calculateCustomerAverage(
        customerHours,
        customerRides
    )

    stationStatistics = calculateStationStatistics(
        bookingData
    )

    print("\n===== CUSTOMER CYCLING HOURS =====")

    for customer, hours in sorted(
        customerHours.items()
    ):

        print(f"{customer}: {hours} hour(s)")

    print("\n===== CUSTOMER RIDE COUNTS =====")

    for customer, rides in sorted(
        customerRides.items()
    ):

        print(f"{customer}: {rides} ride(s)")

    print("\n===== AVERAGE CUSTOMER RIDE DURATION =====")

    for customer, average in sorted(
        customerAverage.items()
    ):

        print(f"{customer}: {average:.2f} hours")

    print("\n===== CUSTOMER SUMMARY =====")

    displayCustomerTable(
        customerHours,
        customerRides
    )

    print("\n===== STATION ACTIVITY SUMMARY =====")

    displayStationTable(stationStatistics)

    print("\n===== UNIQUE STATION VISITORS =====")

    for station, details in sorted(
        stationStatistics.items()
    ):

        print(
            station + ":",
            sorted(details["customers"])
        )

    print("\n===== BUSIEST STATIONS =====")

    busiestStations, highestBookings = (
        findBusiestStations(stationStatistics)
    )

    if busiestStations:

        print(
            "Busiest station(s):",
            ", ".join(busiestStations)
        )

        print(
            "Highest booking count:",
            highestBookings
        )

    else:

        print("No station activity recorded.")

    print("\n===== MOST ACTIVE CUSTOMER =====")

    if customerHours:

        highestHours = max(
            customerHours.values()
        )

        activeCustomers = [
            customer
            for customer, hours in customerHours.items()
            if hours == highestHours
        ]

        print(
            "Most active customer(s):",
            ", ".join(sorted(activeCustomers))
        )

        print("Total cycling hours:", highestHours)

    else:

        print("No customer activity recorded.")

    print("\n===== LOYALTY DISCOUNT ANALYSIS =====")

    recordedCustomers = set(customerHours.keys())

    activeRecordedLoyalCustomers = (
        loyalCustomers.intersection(recordedCustomers)
    )

    print(
        "Existing loyal customers with recorded rides:",
        sorted(activeRecordedLoyalCustomers)
    )

    print(
        "Formal discount eligibility rules are not supplied."
    )

    print("\n===== OVERALL BOOKING STATISTICS =====")

    print(
        "Total recorded customers:",
        len(customerHours)
    )

    print(
        "Total bookings:",
        sum(customerRides.values())
    )

    print(
        "Total cycling hours:",
        sum(customerHours.values())
    )

    print(
        "Total active stations:",
        len(stationStatistics)
    )

    demonstrateDictionaryMethods(customerHours)


# PHASE 5: FINAL REPORT GENERATION

# Format customer and station names
def formatCustomerNames(customers):

    if not customers:

        return "None"

    return ", ".join(sorted(customers))


# Display report subsection
def displayReportSection(heading):

    print("\n" + "-" * 70)

    print(heading)

    print("-" * 70)


# Generate final business analytics report
def generateFinalReport():

    (
        customersMonthOne,
        customersMonthTwo,
        allCustomers,
        regularCustomers,
        newCustomers,
        inactiveCustomers,
        changedCustomers
    ) = analyseCustomers(
        customerListMonthOne,
        customerListMonthTwo
    )

    customerHours = calculateCustomerHours(
        bookingData
    )

    customerRides = calculateCustomerRides(
        bookingData
    )

    stationStatistics = calculateStationStatistics(
        bookingData
    )

    busiestStations, highestBookings = (
        findBusiestStations(stationStatistics)
    )

    totalBookings = len(bookingData)

    totalHours = sum(customerHours.values())

    averageDuration = (
        totalHours / totalBookings
        if totalBookings else 0
    )

    retentionRate = (
        len(regularCustomers)
        / len(customersMonthOne) * 100
        if customersMonthOne else 0
    )

    growthRate = (
        (
            len(customersMonthTwo)
            - len(customersMonthOne)
        ) / len(customersMonthOne) * 100
        if customersMonthOne else None
    )

    activeLoyalCustomers = (
        loyalCustomers.intersection(customersMonthTwo)
    )

    potentialLoyalCustomers = (
        regularCustomers.difference(loyalCustomers)
    )

    weekdayBookings = [
        booking
        for booking in bookingData
        if booking[2] == "Weekday"
    ]

    weekendBookings = [
        booking
        for booking in bookingData
        if booking[2] == "Weekend"
    ]

    displaySection("PHASE 5: CITYBIKEGO FINAL ANALYTICS REPORT")

    print("Company: CityBikeGo")
    print("Location: Leeds")
    print("Department: Data Analytics")
    print("Reporting period: Month One and Month Two")

    # Section 1
    displayReportSection("SECTION 1: CUSTOMER OVERVIEW")

    print(
        "Unique customers in Month One:",
        len(customersMonthOne)
    )

    print(
        "Unique customers in Month Two:",
        len(customersMonthTwo)
    )

    print(
        "Total unique customers across both months:",
        len(allCustomers)
    )

    print(
        "All customers:",
        formatCustomerNames(allCustomers)
    )

    # Section 2
    displayReportSection("SECTION 2: CUSTOMER CLASSIFICATION")

    print(
        "Regular customers:",
        formatCustomerNames(regularCustomers)
    )

    print(
        "Number of regular customers:",
        len(regularCustomers)
    )

    print(
        "New customers:",
        formatCustomerNames(newCustomers)
    )

    print(
        "Number of new customers:",
        len(newCustomers)
    )

    print(
        "Inactive customers:",
        formatCustomerNames(inactiveCustomers)
    )

    print(
        "Number of inactive customers:",
        len(inactiveCustomers)
    )

    print(
        f"Customer retention rate: {retentionRate:.2f}%"
    )

    if growthRate is None:

        print("Monthly customer growth: N/A")

    else:

        print(
            f"Monthly customer growth: {growthRate:.2f}%"
        )

    # Section 3
    displayReportSection("SECTION 3: STATION PERFORMANCE")

    displayStationTable(stationStatistics)

    print(
        "\nTotal active stations:",
        len(stationStatistics)
    )

    print(
        "Busiest station(s):",
        formatCustomerNames(busiestStations)
    )

    print(
        "Highest number of bookings:",
        highestBookings
    )

    if stationStatistics:

        highestStationHours = max(
            details["hours"]
            for details in stationStatistics.values()
        )

        longestUsageStations = [
            station
            for station, details in stationStatistics.items()
            if details["hours"] == highestStationHours
        ]

        print(
            "Station(s) with highest cycling hours:",
            formatCustomerNames(longestUsageStations)
        )

        print(
            "Highest station cycling hours:",
            highestStationHours
        )

    # Section 4
    displayReportSection(
        "SECTION 4: CUSTOMER CYCLING PERFORMANCE"
    )

    displayCustomerTable(
        customerHours,
        customerRides
    )

    if customerHours:

        highestHours = max(
            customerHours.values()
        )

        mostActiveCustomers = [
            customer
            for customer, hours in customerHours.items()
            if hours == highestHours
        ]

        print(
            "\nMost active customer(s):",
            formatCustomerNames(mostActiveCustomers)
        )

        print(
            "Highest customer cycling hours:",
            highestHours
        )

    # Section 5
    displayReportSection("SECTION 5: LOYALTY ANALYSIS")

    print(
        "Existing loyal customers:",
        formatCustomerNames(loyalCustomers)
    )

    print(
        "Active loyal customers:",
        formatCustomerNames(activeLoyalCustomers)
    )

    print(
        "Potential new loyalty candidates:",
        formatCustomerNames(potentialLoyalCustomers)
    )

    print(
        "Total active loyal customers:",
        len(activeLoyalCustomers)
    )

    print(
        "Note: Formal discount eligibility rules "
        "have not been supplied."
    )

    # Section 6
    displayReportSection(
        "SECTION 6: WEEKDAY AND WEEKEND ACTIVITY"
    )

    print(
        "Weekday bookings:",
        len(weekdayBookings)
    )

    print(
        "Weekday cycling hours:",
        calculateBookingHours(weekdayBookings)
    )

    print(
        "Weekend bookings:",
        len(weekendBookings)
    )

    print(
        "Weekend cycling hours:",
        calculateBookingHours(weekendBookings)
    )

    # Section 7
    displayReportSection("SECTION 7: OVERALL PERFORMANCE")

    print("Total booking records:", totalBookings)

    print("Total recorded cycling hours:", totalHours)

    print(
        "Customers with booking records:",
        len(customerHours)
    )

    print(
        f"Average booking duration: {averageDuration:.2f} hours"
    )

    # Section 8
    displayReportSection(
        "SECTION 8: BUSINESS RECOMMENDATIONS"
    )

    recommendations = []

    if busiestStations:

        recommendations.append(
            "Monitor bicycle availability at "
            + formatCustomerNames(busiestStations)
            + "."
        )

    if inactiveCustomers:

        recommendations.append(
            "Consider re-engagement offers for "
            + formatCustomerNames(inactiveCustomers)
            + "."
        )

    if potentialLoyalCustomers:

        recommendations.append(
            "Review loyalty membership for "
            + formatCustomerNames(potentialLoyalCustomers)
            + "."
        )

    if len(weekdayBookings) > len(weekendBookings):

        recommendations.append(
            "Review bicycle availability during weekdays."
        )

    elif len(weekendBookings) > len(weekdayBookings):

        recommendations.append(
            "Review bicycle availability during weekends."
        )

    recommendations.append(
        "Collect more booking records before making "
        "long-term operational decisions."
    )

    for number, recommendation in enumerate(
        recommendations,
        start=1
    ):

        print(f"{number}. {recommendation}")

    # Section 9
    displayReportSection("SECTION 9: DATA LIMITATIONS")

    print(
        "The booking sample contains no dates "
        "or unique booking IDs."
    )

    print(
        "Monthly customer lists and booking records "
        "are analysed separately."
    )

    print(
        "Loyalty discount thresholds are not specified."
    )

    print(
        "Results represent the supplied sample data only."
    )

    displaySection("END OF ANALYTICS REPORT")


# PHASE 6: AUTOMATED TESTING AND FINAL REFLECTION


# Test Phase 1
def testStarterData():

    print("\n===== PHASE 1 AUTOMATED TESTING =====")

    assert isinstance(customerListMonthOne, list)

    assert isinstance(customerListMonthTwo, list)

    assert isinstance(bookingData, list)

    assert isinstance(loyalCustomers, set)

    assert len(customerListMonthOne) == 6

    assert len(customerListMonthTwo) == 6

    assert len(bookingData) == 5

    assert all(
        isinstance(booking, tuple)
        for booking in bookingData
    )

    assert all(
        len(booking) == 4
        for booking in bookingData
    )

    print("Starter data structure tests passed.")

    print("Booking record structure tests passed.")

    print("All Phase 1 tests passed successfully.")


# Test Phase 2
def testCustomerAnalysis():

    print("\n===== PHASE 2 AUTOMATED TESTING =====")

    originalMonthOne = customerListMonthOne.copy()

    originalMonthTwo = customerListMonthTwo.copy()

    (
        monthOne,
        monthTwo,
        allCustomers,
        regularCustomers,
        newCustomers,
        inactiveCustomers,
        changedCustomers
    ) = analyseCustomers(
        customerListMonthOne,
        customerListMonthTwo
    )

    assert len(monthOne) == 4

    assert len(monthTwo) == 5

    assert allCustomers == {
        "Ali", "Ben", "Cara",
        "Dana", "Ella", "Frank"
    }

    assert regularCustomers == {
        "Ali", "Ben", "Cara"
    }

    assert newCustomers == {
        "Ella", "Frank"
    }

    assert inactiveCustomers == {"Dana"}

    assert changedCustomers == {
        "Dana", "Ella", "Frank"
    }

    assert loyalCustomers.issubset(
        regularCustomers
    )

    assert monthTwo.issuperset(
        loyalCustomers
    )

    assert newCustomers.isdisjoint(
        inactiveCustomers
    )

    assert regularCustomers.isdisjoint(
        newCustomers
    )

    # Empty collection test
    emptyResults = analyseCustomers([], [])

    assert all(
        len(result) == 0
        for result in emptyResults
    )

    # Duplicate customer test
    duplicateResults = analyseCustomers(
        ["Ali", "Ali", "Ali"],
        ["Ali", "Ali"]
    )

    assert duplicateResults[0] == {"Ali"}

    assert duplicateResults[1] == {"Ali"}

    # Completely different customers
    differentResults = analyseCustomers(
        ["Ali"],
        ["Ben"]
    )

    assert differentResults[3] == set()

    assert differentResults[4] == {"Ben"}

    assert differentResults[5] == {"Ali"}

    # Verify original lists
    assert customerListMonthOne == originalMonthOne

    assert customerListMonthTwo == originalMonthTwo

    print("Unique customer tests passed.")

    print("Set union tests passed.")

    print("Set intersection tests passed.")

    print("Set difference tests passed.")

    print("Symmetric difference tests passed.")

    print("Subset and superset tests passed.")

    print("Disjoint set tests passed.")

    print("Empty collection tests passed.")

    print("Duplicate removal tests passed.")

    print("Original data verification passed.")

    print("All Phase 2 tests passed successfully.")


# Test Phase 3
def testTupleAnalysis():

    print("\n===== PHASE 3 AUTOMATED TESTING =====")

    originalBookings = bookingData.copy()

    firstBooking = bookingData[0]

    assert isinstance(firstBooking, tuple)

    assert len(firstBooking) == 4

    assert firstBooking[0] == "Ali"

    assert firstBooking[1] == "StationA"

    assert firstBooking[-1] == 2

    customerId, stationName, dayType, durationHours = (
        firstBooking
    )

    assert customerId == "Ali"

    assert stationName == "StationA"

    assert dayType == "Weekday"

    assert durationHours == 2

    assert firstBooking[:2] == (
        "Ali", "StationA"
    )

    assert firstBooking[2:] == (
        "Weekday", 2
    )

    assert firstBooking.count("Ali") == 1

    assert firstBooking.index("StationA") == 1

    assert len(
        firstBooking + ("Completed",)
    ) == 5

    assert ("Weekday",) * 3 == (
        "Weekday", "Weekday", "Weekday"
    )

    assert "Ali" in firstBooking

    assert "Frank" not in firstBooking

    # Test tuple immutability
    try:

        firstBooking[0] = "Frank"

    except TypeError:

        pass

    else:

        raise AssertionError(
            "Tuple immutability test failed."
        )

    # Duplicate booking test
    duplicateSample = bookingData + [
        bookingData[0],
        bookingData[1]
    ]

    assert len(duplicateSample) == 7

    assert removeDuplicateBookings(
        duplicateSample
    ) == bookingData

    # Empty booking collection
    assert removeDuplicateBookings([]) == []

    assert calculateBookingHours([]) == 0

    # Customer search
    aliBookings = findCustomerBookings(
        bookingData,
        "Ali"
    )

    assert len(aliBookings) == 2

    assert calculateBookingHours(aliBookings) == 5

    assert findCustomerBookings(
        bookingData,
        "Frank"
    ) == []

    # Station search
    stationBookings = findStationBookings(
        bookingData,
        "StationA"
    )

    assert len(stationBookings) == 2

    assert calculateBookingHours(stationBookings) == 5

    assert findStationBookings(
        bookingData,
        "UnknownStation"
    ) == []

    # Duration test
    assert calculateBookingHours(bookingData) == 10

    # Conversion tests
    assert len(set(bookingData)) == 5

    assert isinstance(
        tuple(set(bookingData)),
        tuple
    )

    stationPairs = {
        ("StationA", "Leeds"),
        ("StationB", "Leeds"),
        ("StationC", "Leeds")
    }

    assert dict(stationPairs)["StationA"] == "Leeds"

    assert bookingData == originalBookings

    print("Tuple structure tests passed.")

    print("Tuple indexing tests passed.")

    print("Tuple unpacking tests passed.")

    print("Tuple slicing tests passed.")

    print("Tuple method tests passed.")

    print("Tuple concatenation tests passed.")

    print("Tuple repetition tests passed.")

    print("Tuple membership tests passed.")

    print("Tuple immutability tests passed.")

    print("Duplicate removal tests passed.")

    print("Customer search tests passed.")

    print("Station search tests passed.")

    print("Booking duration tests passed.")

    print("Data conversion tests passed.")

    print("Original booking verification passed.")

    print("All Phase 3 tests passed successfully.")


# Test Phase 4
def testDictionaryAnalysis():

    print("\n===== PHASE 4 AUTOMATED TESTING =====")

    originalBookings = bookingData.copy()

    customerHours = calculateCustomerHours(
        bookingData
    )

    customerRides = calculateCustomerRides(
        bookingData
    )

    stationStatistics = calculateStationStatistics(
        bookingData
    )

    assert customerHours == {
        "Ali": 5,
        "Ben": 1,
        "Cara": 2,
        "Ella": 2
    }

    assert customerRides == {
        "Ali": 2,
        "Ben": 1,
        "Cara": 1,
        "Ella": 1
    }

    assert stationStatistics["StationA"]["bookings"] == 2

    assert stationStatistics["StationB"]["bookings"] == 2

    assert stationStatistics["StationC"]["bookings"] == 1

    assert stationStatistics["StationA"]["customers"] == {
        "Ali"
    }

    assert stationStatistics["StationB"]["customers"] == {
        "Ben", "Ella"
    }

    assert stationStatistics["StationC"]["customers"] == {
        "Cara"
    }

    assert stationStatistics["StationA"]["hours"] == 5

    assert stationStatistics["StationB"]["hours"] == 3

    assert stationStatistics["StationC"]["hours"] == 2

    assert findBusiestStations(
        stationStatistics
    ) == (["StationA", "StationB"], 2)

    customerAverage = calculateCustomerAverage(
        customerHours,
        customerRides
    )

    assert customerAverage == {
        "Ali": 2.5,
        "Ben": 1.0,
        "Cara": 2.0,
        "Ella": 2.0
    }

    # Test get()
    assert customerHours.get("Frank", 0) == 0

    # Test copy()
    copiedDictionary = customerHours.copy()

    copiedDictionary["Ali"] = 100

    assert customerHours["Ali"] == 5

    # Test setdefault()
    copiedDictionary.setdefault("Frank", 0)

    assert copiedDictionary["Frank"] == 0

    # Test update()
    copiedDictionary.update({"Frank": 3})

    assert copiedDictionary["Frank"] == 3

    # Test pop()
    assert copiedDictionary.pop("Frank") == 3

    # Test popitem()
    assert copiedDictionary.popitem() == ("Ella", 2)

    # Test clear()
    copiedDictionary.clear()

    assert copiedDictionary == {}

    # Test keys()
    assert set(customerHours.keys()) == {
        "Ali", "Ben", "Cara", "Ella"
    }

    # Test values()
    assert sum(customerHours.values()) == 10

    # Test items()
    assert dict(
        set(customerHours.items())
    ) == customerHours

    # Test fromkeys()
    initialHours = dict.fromkeys(
        ["Ali", "Ben"],
        0
    )

    assert initialHours == {
        "Ali": 0,
        "Ben": 0
    }

    # Empty dataset tests
    assert calculateCustomerHours([]) == {}

    assert calculateCustomerRides([]) == {}

    assert calculateStationStatistics([]) == {}

    assert findBusiestStations({}) == ([], 0)

    assert calculateCustomerAverage({}, {}) == {}

    # Single station test
    singleStation = calculateStationStatistics([
        ("Ali", "StationA", "Weekday", 2)
    ])

    assert findBusiestStations(
        singleStation
    ) == (["StationA"], 1)

    # Original data verification
    assert bookingData == originalBookings

    print("Customer cycling hours tests passed.")

    print("Customer ride count tests passed.")

    print("Station booking count tests passed.")

    print("Unique station visitor tests passed.")

    print("Station cycling hours tests passed.")

    print("Busiest station tests passed.")

    print("Tied station tests passed.")

    print("Average ride duration tests passed.")

    print("All 11 dictionary method tests passed.")

    print("Dictionary conversion tests passed.")

    print("Empty dataset tests passed.")

    print("Single station tests passed.")

    print("Original data verification passed.")

    print("All Phase 4 tests passed successfully.")


# Test Phase 5
def testFinalReport():

    print("\n===== PHASE 5 AUTOMATED TESTING =====")

    originalMonthOne = customerListMonthOne.copy()

    originalMonthTwo = customerListMonthTwo.copy()

    originalBookings = bookingData.copy()

    (
        monthOne,
        monthTwo,
        allCustomers,
        regularCustomers,
        newCustomers,
        inactiveCustomers,
        changedCustomers
    ) = analyseCustomers(
        customerListMonthOne,
        customerListMonthTwo
    )

    assert len(monthOne) == 4

    assert len(monthTwo) == 5

    assert len(allCustomers) == 6

    assert len(regularCustomers) == 3

    assert len(newCustomers) == 2

    assert len(inactiveCustomers) == 1

    retentionRate = (
        len(regularCustomers)
        / len(monthOne) * 100
    )

    growthRate = (
        (len(monthTwo) - len(monthOne))
        / len(monthOne) * 100
    )

    assert retentionRate == 75

    assert growthRate == 25

    customerHours = calculateCustomerHours(
        bookingData
    )

    customerRides = calculateCustomerRides(
        bookingData
    )

    assert sum(customerHours.values()) == 10

    assert sum(customerRides.values()) == 5

    assert len(customerHours) == 4

    assert sum(
        customerHours.values()
    ) / len(bookingData) == 2

    stationStatistics = calculateStationStatistics(
        bookingData
    )

    assert len(stationStatistics) == 3

    assert findBusiestStations(
        stationStatistics
    ) == (["StationA", "StationB"], 2)

    assert loyalCustomers.intersection(
        monthTwo
    ) == {"Ali", "Cara"}

    assert regularCustomers.difference(
        loyalCustomers
    ) == {"Ben"}

    assert formatCustomerNames(
        {"Ben", "Ali"}
    ) == "Ali, Ben"

    assert formatCustomerNames(set()) == "None"

    weekdayBookings = [
        booking
        for booking in bookingData
        if booking[2] == "Weekday"
    ]

    weekendBookings = [
        booking
        for booking in bookingData
        if booking[2] == "Weekend"
    ]

    assert len(weekdayBookings) == 3

    assert len(weekendBookings) == 2

    assert calculateBookingHours(weekdayBookings) == 7

    assert calculateBookingHours(weekendBookings) == 3

    assert customerListMonthOne == originalMonthOne

    assert customerListMonthTwo == originalMonthTwo

    assert bookingData == originalBookings

    print("Customer summary tests passed.")

    print("Customer classification tests passed.")

    print("Retention and growth tests passed.")

    print("Station performance tests passed.")

    print("Booking statistics tests passed.")

    print("Loyalty analysis tests passed.")

    print("Weekday and weekend tests passed.")

    print("Report formatting helper tests passed.")

    print("Original data verification passed.")

    print("All Phase 5 tests passed successfully.")


# Execute all automated tests
def runAllTests():

    displaySection("PHASE 6: COMPLETE AUTOMATED TESTING")

    testStarterData()

    testCustomerAnalysis()

    testTupleAnalysis()

    testDictionaryAnalysis()

    testFinalReport()

    displaySection("ALL AUTOMATED TESTS PASSED SUCCESSFULLY")


# Display final reflection
def displayReflection():

    displaySection("PHASE 6: FINAL REFLECTION")

    print("\nQUESTION 1: WHY WERE SETS ESSENTIAL?")

    print(
        "Sets automatically remove duplicate customer "
        "entries and support efficient membership operations. "
        "Union identifies all unique customers, intersection "
        "identifies returning customers, and difference "
        "distinguishes new and inactive customers."
    )

    print("\nQUESTION 2: WHY CHOOSE TUPLES?")

    print(
        "Tuples provide an ordered and immutable structure "
        "for storing bicycle booking records. Indexing and "
        "unpacking allow individual attributes to be accessed "
        "efficiently, while immutability prevents accidental "
        "modification of booking information."
    )

    print("\nQUESTION 3: WHY USE DICTIONARIES?")

    print(
        "Dictionaries provide efficient key-value mappings "
        "between customer identifiers, station names and "
        "their associated statistics. Methods such as get "
        "and setdefault simplify aggregation, while nested "
        "dictionaries and sets support detailed analysis."
    )

    print("\n===== FINAL WRITTEN SUMMARY =====")

    summaryLines = [
        "1. Sets eliminate duplicate customer entries.",
        "2. Set operations support customer classification.",
        "3. Tuples provide immutable booking records.",
        "4. Indexing and unpacking improve data access.",
        "5. Dictionaries aggregate customer and station data.",
        "6. Dictionary methods support efficient data handling.",
        "7. Reusable functions improve code maintainability.",
        "8. Automated assertions verify analytical calculations.",
        "9. StationA and StationB are jointly busiest.",
        "10. More detailed booking records would improve analysis."
    ]

    for line in summaryLines:

        print(line)

# MAIN PROGRAM


def main():

    # Phase 1: Project setup
    displayHeader()

    displayStarterData()

    # Phase 2: Customer set analysis
    displayCustomerAnalysis()

    # Phase 3: Tuple booking analysis
    displayTupleAnalysis()

    # Phase 4: Dictionary aggregation
    displayDictionaryAnalysis()

    # Phase 5: Final report
    generateFinalReport()

    # Phase 6: Automated testing
    runAllTests()

    # Phase 6: Reflection
    displayReflection()

    # Final completion message
    displaySection("WEEK 9 WORKSHOP COMPLETION")

    print("Phase 1: Project setup completed.")

    print("Phase 2: Customer set analysis completed.")

    print("Phase 3: Tuple booking analysis completed.")

    print("Phase 4: Dictionary aggregation completed.")

    print("Phase 5: Final report generation completed.")

    print("Phase 6: Reflection and testing completed.")

    print("\nTotal phases completed: 6 out of 6")

    print("CityBikeGo workshop completed successfully.")

    print("=" * 70)


# Program entry point
if __name__ == "__main__":

    main()
