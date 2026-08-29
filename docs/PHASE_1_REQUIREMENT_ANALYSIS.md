# PHASE 1: Requirement Analysis with Gen AI

## Project: AI-Powered Test Automation for Flight Booking

### Requirement Document

#### Overview
Build a comprehensive AI-driven test automation solution for MakeMyTrip's multi-city flight booking system.

#### Functional Requirements

**FR-1: Multi-City Flight Search**
- User can select multiple routes
- Each route requires: departure city, arrival city, date
- Support minimum 3 routes per booking
- Date selection: future dates only
- Auto-dismiss website popups

**FR-2: Traveller Management**
- Support 1-9 adults
- Support 0-6 children
- Children age: 2-11 years
- Mandatory fields: name, age, gender, email, phone
- Optional fields: passport, frequent flyer number

**FR-3: Travel Class Selection**
- Economy
- Business
- First Class

**FR-4: Search Results & Filtering**
- Display flights within 10 seconds
- Filter by: airline, departure time, flight type (nonstop/connecting)
- Sort by: price, duration, departure time
- Display: airline name, flight number, times, duration, price

**FR-5: Seat Selection**
- Render seat map for each leg
- Show seat availability
- Support window, middle, aisle preferences
- Capture selected seat numbers and prices

**FR-6: Add-on Services**
- Baggage: 15kg, 20kg, 30kg options
- Meals: Vegetarian, Non-Veg, Special diets
- Travel insurance: multiple plans
- GST for business bookings

**FR-7: Booking Summary**
- Display all charges with amounts
- Line items: fare, seats, baggage, meals, insurance, convenience fee, taxes
- Grand total calculation
- Payment gateway integration

#### Non-Functional Requirements

**NFR-1: Performance**
- Search results load within 10 seconds
- Page response time < 2 seconds
- Concurrent users: 1000+

**NFR-2: Security**
- SSL/TLS encryption for all transactions
- PCI DSS compliance for payments
- Password validation (min 8 chars, special characters)

**NFR-3: Compatibility**
- Chrome latest version
- Firefox latest version
- Edge latest version
- Mobile responsive design

**NFR-4: Reliability**
- 99.9% uptime
- Session timeout after 30 minutes of inactivity
- Graceful error handling

**NFR-5: Usability**
- Intuitive UI
- Clear error messages
- Accessibility (WCAG 2.1 AA)

#### Potential Test Scenarios

1. **Happy Path Tests**
   - Complete multi-city booking with all services
   - Booking with minimal configuration
   - Payment processing

2. **Negative Tests**
   - Invalid date selection
   - Missing mandatory fields
   - Duplicate route selection
   - Seat already booked
   - Payment failure

3. **Boundary Tests**
   - Maximum travelers (9 adults)
   - Minimum travelers (1 adult)
   - Max baggage weight
   - Age boundaries for children

4. **Performance Tests**
   - Search with 1000+ flights
   - Concurrent user bookings
   - Peak hour load testing

5. **Security Tests**
   - SQL injection attempts
   - XSS vulnerability checks
   - Session hijacking prevention

#### Requirement Traceability Matrix (RTM)

| Req ID | Requirement | Test Case ID | Status |
|--------|------------|--------------|--------|
| FR-1 | Multi-city flight search | TC_001-TC_005 | Mapped |
| FR-2 | Traveller management | TC_006-TC_010 | Mapped |
| FR-3 | Travel class selection | TC_011-TC_013 | Mapped |
| FR-4 | Search results & filtering | TC_014-TC_020 | Mapped |
| FR-5 | Seat selection | TC_021-TC_025 | Mapped |
| FR-6 | Add-on services | TC_026-TC_030 | Mapped |
| FR-7 | Booking summary | TC_031-TC_035 | Mapped |

#### Key Assumptions

1. Base URL: https://www.makemytrip.com
2. Test data created through UI automation
3. Payment processing simulated/mocked in test environment
4. Chrome WebDriver used as primary browser
5. Python with Selenium/Playwright for automation
6. BDD framework (pytest-bdd) for test organization

#### Constraints

1. Test execution time per scenario: < 5 minutes
2. No production data usage
3. Test environment isolation required
4. API rate limiting: 100 requests/minute

#### Success Criteria

1. Minimum 20 test scenarios covering positive and negative cases
2. Test coverage > 80% for critical flows
3. All tests executable and repeatable
4. Clear test reports with defect details
5. Documented test cases and procedures
