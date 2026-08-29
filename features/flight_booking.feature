Feature: Multi-City Flight Booking with Ancillary Services on MakeMyTrip
  Description: Comprehensive test suite for multi-city flight booking with all positive and negative validations
  Scenario Count: 20+ test scenarios covering all combinations
  Base URL: https://www.makemytrip.com

  Background:
    Given User navigates to MakeMyTrip homepage
    And User dismisses all popups and notifications

  # Positive Test Scenarios

  Scenario: Verify multi-city tab selection and route addition
    When User clicks on "Multi-city" tab
    And User adds first route from "Delhi" to "Mumbai" with date "15 days ahead"
    And User adds second route from "Mumbai" to "Bangalore" with date "20 days ahead"
    And User adds third route from "Bangalore" to "Delhi" with date "30 days ahead"
    Then All three route fields should populate correctly
    And User should see route summary with all cities and dates

  Scenario: Verify traveller count and class selection
    When User adds 2 Adults and 1 Child with valid age 8
    And User selects travel class as "Economy"
    And User initiates search
    Then Search results should load within 10 seconds
    And Route summary header should display 2 Adults, 1 Child, Economy

  Scenario: Verify filter application - flight type
    Given User is on search results page with flights loaded
    When User applies filter for "Nonstop" flights
    Then Only nonstop flights should display in results
    And Filter chip should show active status with count

  Scenario: Verify filter application - preferred airlines
    Given User is on search results page with flights loaded
    When User selects "Air India" and "Indigo" airlines
    Then Only selected airline flights should display
    And Active filter count should update dynamically

  Scenario: Verify filter application - departure time slots
    Given User is on search results page with flights loaded
    When User filters by departure time "Early Morning (5 AM - 9 AM)" for first leg
    Then Only flights in selected time range should display
    And Time filter chips should show active status

  Scenario: Verify sort by price
    Given User is on search results page with flights loaded
    When User sorts results by "Price: Low to High"
    Then Flights should display in ascending price order
    And Flight list should refresh asynchronously

  Scenario: Verify sort by duration
    Given User is on search results page with flights loaded
    When User sorts results by "Duration: Short to Long"
    Then Flights should display in ascending duration order
    And List should update without page reload

  Scenario: Extract and store flight details for first leg
    Given User is on search results page with flights loaded
    When User extracts details of first 3 flights for leg 1
    Then Details should include airline name, flight number, departure time, arrival time, duration, price
    And Details should be stored in structured format {leg1:{flight1:{...}, flight2:{...}, flight3:{...}}}

  Scenario: Extract and store flight details for all three legs
    Given User has selected multi-city routes
    When User extracts first 3 flight options for each leg
    Then All flight details should be extracted and organized as {leg1:{...}, leg2:{...}, leg3:{...}}
    And Data should be saved for booking reference

  Scenario: Book selected flight combination
    Given User has selected flights for all three legs
    When User clicks on Book button
    And User fills mandatory traveller details (name, age, gender for 2 adults and 1 child)
    Then Booking page should load successfully
    And Traveller information form should be displayed

  Scenario: Verify email and phone validation
    Given User is on traveller details page
    When User enters invalid email format "test@invalid"
    Then Email validation error should display
    When User enters valid email "test@example.com"
    Then Email validation should pass
    When User enters invalid phone "12345"
    Then Phone validation error should display
    When User enters valid 10-digit phone "9876543210"
    Then Phone validation should pass

  Scenario: Add frequent flyer number
    Given User is filling traveller details
    When User adds frequent flyer number for first adult "1234567890"
    Then Frequent flyer number should save successfully
    And Loyalty points should be displayed (if applicable)

  Scenario: Verify seat selection page renders for all legs
    Given User has submitted traveller details
    When User navigates to seat selection page
    Then Seat map should render for all three legs
    And Seat availability should display correctly

  Scenario: Select seats and capture details
    Given User is on seat selection page with seat maps visible
    When User selects window seat for leg 1, aisle seat for leg 2, middle seat for leg 3
    Then Selected seats should highlight on seat map
    And Seat numbers should be captured: leg1_seat, leg2_seat, leg3_seat
    And Individual seat prices should display per leg

  Scenario: Add extra baggage for multiple legs
    Given User is on baggage management page
    When User adds 20kg baggage for leg 1
    And User adds 30kg baggage for leg 2
    And User adds 20kg baggage for leg 3
    Then Baggage charges should display per leg
    And Total baggage fee should calculate correctly

  Scenario: Add meal preferences
    Given User is on meal selection page
    When User selects "Vegetarian" meal for leg 1
    And User selects "Non-Vegetarian" meal for leg 2
    And User selects "Special - Diabetic" meal for leg 3
    Then Meal preferences should save per leg
    And Add-on summary should display meal charges (if applicable)

  Scenario: Add travel insurance
    Given User is on insurance selection page
    When User selects travel insurance plan "Comprehensive Coverage - 500"
    Then Insurance plan details should display
    And Insurance premium should be added to final amount

  Scenario: Verify GST details for business booking
    Given User checks "Business Booking" option
    When User enters company name "Test Company Pvt Ltd"
    And User enters GSTIN "27AAAAT1234H1Z0"
    Then GST fields should validate successfully
    And GST details should display on booking summary

  Scenario: Verify booking summary line items
    Given User is on booking summary page
    When User reviews all line items
    Then Summary should display: base fare, seat charges, baggage fees, meal charges, insurance premium, convenience fee, taxes
    And Each line item should show amount with two decimal places

  Scenario: Calculate and verify grand total
    Given User is on booking summary page with all charges visible
    When User calculates expected total: sum(base_fare + seat_charges + baggage + meals + insurance + convenience_fee + taxes)
    And User compares calculated total with displayed grand total
    Then Difference should be within ±2% tolerance (for rounding/dynamic pricing)
    When User proceeds to payment gateway
    Then Payment options should load within 5 seconds

  # Negative Test Scenarios

  Scenario: Verify validation when routes are not selected
    When User attempts to search without selecting any routes
    Then Error message "Please select at least one route" should display

  Scenario: Verify validation for past dates
    When User attempts to add route with date "5 days ago"
    Then Error message "Select a future date" should display
    And Date selection should not allow past dates

  Scenario: Verify validation for duplicate routes
    When User adds route from "Delhi" to "Mumbai" for leg 1
    And User adds same route from "Delhi" to "Mumbai" for leg 2
    Then Warning message should display suggesting different destinations

  Scenario: Verify invalid traveller age validation
    When User selects 1 Child
    And User enters age "2" (less than minimum)
    Then Error message "Child age must be between 2-11 years" should display

  Scenario: Verify negative - search timeout handling
    Given Search results page is experiencing slow loading
    When Search takes more than 30 seconds
    Then Timeout error message should display
    And User should get option to retry search

  Scenario: Verify negative - empty search results
    When User searches for routes with very rare city combinations
    Then "No flights found" message should display
    And User should get suggestions to modify search criteria

  Scenario: Verify negative - seat already booked
    Given User is on seat selection page
    When User attempts to select an already booked seat
    Then Seat should remain unselectable
    And Error message should display

  Scenario: Verify negative - baggage weight exceeded
    When User attempts to add baggage exceeding maximum allowed weight
    Then Error message "Maximum baggage weight exceeded" should display
    And System should show max allowed weight

  Scenario: Verify payment gateway failure
    Given User is on payment page
    When User enters invalid card details
    And User attempts payment
    Then Payment should fail
    And Error message with retry option should display

  Scenario: Verify negative - session timeout during booking
    Given User is filling booking details
    When Session expires due to inactivity
    Then User should be redirected to login page
    And Partially filled data should be saved (if applicable)
