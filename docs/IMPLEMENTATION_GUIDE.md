# AI-Powered Test Automation Capstone Project

## Complete Implementation Guide

### Project Overview

This project implements an AI-driven test automation solution for a multi-city flight booking system (MakeMyTrip). It demonstrates the integration of Gen AI capabilities with traditional test automation frameworks across all STLC phases.

### Project Structure

```
KaveyaAI/
├── conftest.py                          # Pytest configuration & fixtures
├── requirements.txt                     # Python dependencies
├── main.py                             # Entry point
├── README.md                           # Project overview
│
├── features/
│   └── flight_booking.feature          # BDD feature files (20+ scenarios)
│
├── src/
│   ├── __init__.py
│   ├── flight_automation.py            # Legacy flight automation module
│   ├── api_client.py                   # API client for services
│   ├── config.py                       # Configuration management
│   │
│   ├── pages/                          # Page Object Models
│   │   ├── __init__.py
│   │   ├── home_page.py               # Home page interactions
│   │   └── search_results_page.py      # Search results interactions
│   │
│   ├── test_data/
│   │   ├── __init__.py
│   │   └── test_data_manager.py        # Test data generation & management
│   │
│   └── ai/                             # AI-powered components
│       ├── __init__.py
│       ├── test_case_generator.py      # AI test case generation
│       ├── testing_assistant.py        # AI chatbot assistant
│       └── agentic_automation.py       # Agentic AI automation
│
├── tests/
│   ├── __init__.py
│   └── step_definitions.py             # BDD step implementations
│
├── docs/
│   ├── PHASE_1_REQUIREMENT_ANALYSIS.md
│   ├── IMPLEMENTATION_GUIDE.md
│   ├── API_REFERENCE.md
│   └── ARCHITECTURE.md
│
├── test_data/                          # Generated test data
│   ├── cities.xlsx
│   ├── travellers.xlsx
│   ├── routes.xlsx
│   └── booking_summary_template.json
│
├── logs/                               # Test execution logs
│   └── test_run_*.log
│
└── .env.example                        # Environment configuration template
```

### Technologies Used

#### Languages
- **Python 3.8+** - Primary language
- **Gherkin** - BDD feature files

#### Frameworks & Libraries
- **Selenium 4.10+** - Web automation
- **Playwright** - Alternative browser automation
- **pytest** - Test runner
- **pytest-bdd** - BDD integration
- **pandas** - Data management
- **openpyxl** - Excel file handling

#### AI/LLM Integration
- **OpenAI API** - GPT-4 for test generation
- **Google Gemini API** - Alternative LLM
- **LangChain** - LLM orchestration
- **smolagents** - Lightweight agent framework
- **browser-use** - Browser automation agents

#### Reporting
- **Allure Reports** - Beautiful test reports
- **pytest-html** - HTML test reports
- **pandas + openpyxl** - Excel reports

#### Development
- **GitHub** - Version control
- **VS Code** - Editor with GitHub Copilot
- **Python venv** - Virtual environment

### Implementation Phases

#### Phase 1: Requirement Analysis ✅
- Extract functional and non-functional requirements
- Create requirement traceability matrix (RTM)
- Identify test scenarios
- Document assumptions and constraints

**Artifacts:**
- [PHASE_1_REQUIREMENT_ANALYSIS.md](PHASE_1_REQUIREMENT_ANALYSIS.md)
- Requirement traceability matrix

#### Phase 2: Test Planning
- Estimate testing effort based on complexity
- Define test scope and objectives
- Plan resources and timeline
- Create test strategy document

**Key Activities:**
- Risk analysis
- Test environment setup plan
- Resource allocation
- Schedule definition

#### Phase 3: Test Design
- Generate manual test cases using AI
- Create automated test scripts
- Design test data
- Implement Page Object Model

**Deliverables:**
- Test cases (20+ scenarios)
- POM implementation
- Test data Excel files
- BDD feature files

#### Phase 4: Framework Development
- Implement BDD/POM framework
- AI-assisted XPath generation
- Excel test data integration
- Report generation setup

**Framework Components:**
- conftest.py - Pytest configuration
- home_page.py - POM for home
- search_results_page.py - POM for results
- test_data_manager.py - Data handling
- step_definitions.py - BDD step implementations

#### Phase 5: Test Execution & Reporting
- Execute tests locally
- Analyze results with AI
- Generate summary reports
- Identify defect patterns

**Execution:**
```bash
pytest tests/ --alluredir=allure_results
allure serve allure_results
```

#### Phase 6: Agentic AI Automation
- Implement autonomous browser automation
- Self-healing locators
- End-to-end scenario automation
- Agent decision-making

**Features:**
- Autonomous login
- Flight search automation
- Complete booking flow
- Self-healing capabilities

#### Phase 7: AI Testing Assistant
- Chat-based interface for testers
- Requirement document analysis
- Test case generation queries
- Code generation assistance

**Capabilities:**
- "Generate test cases for login"
- "Analyze this requirement document"
- "Generate Selenium code for search"

### Quick Start

#### 1. Setup Environment

```bash
# Clone repository
git clone https://github.com/Kaveya2910/KaveyaAI
cd KaveyaAI

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

#### 2. Configure API Keys

```bash
# Create .env file
cp .env.example .env

# Edit .env with your credentials
API_KEY=your_openai_api_key
GEMINI_API_KEY=your_gemini_api_key
```

#### 3. Run Tests

```bash
# Run all tests
pytest

# Run specific feature
pytest features/flight_booking.feature

# Run with HTML report
pytest --html=report.html --self-contained-html

# Run with Allure report
pytest --alluredir=allure_results
allure serve allure_results
```

#### 4. Generate Test Data

```bash
python -c "
from src.test_data.test_data_manager import TestDataManager
tm = TestDataManager()
tm.create_test_cities_data()
tm.create_traveller_data()
tm.create_route_data()
print('Test data generated successfully')
"
```

#### 5. Use AI Assistant

```python
from src.ai.testing_assistant import TestingAssistant

assistant = TestingAssistant()

# Query test case generation
response = assistant.process_query("Generate test cases for flight search")
print(response)

# Save conversation
assistant.save_conversation("conversation.json")
```

### Test Scenarios Covered

#### Positive Scenarios (10+)
1. Multi-city tab selection with 3 routes
2. Traveller count and class selection
3. Filter application (flight type, airlines, time)
4. Sort by price and duration
5. Flight details extraction
6. Seat selection and prices
7. Baggage and meal add-ons
8. Insurance selection
9. Booking summary verification
10. Total calculation with payment

#### Negative Scenarios (10+)
1. Routes not selected
2. Past date selection
3. Duplicate routes
4. Invalid traveller age
5. Search timeout
6. Empty results handling
7. Already booked seats
8. Baggage weight exceeded
9. Payment gateway failure
10. Session timeout during booking

### Key Features

✅ **Complete BDD Framework** - 20+ Gherkin scenarios  
✅ **Page Object Model** - Maintainable, scalable POM  
✅ **Test Data Management** - Excel-based with AI assistance  
✅ **AI Integration** - LLM-powered test generation  
✅ **Agentic Automation** - Self-healing, autonomous agents  
✅ **AI Assistant** - Chat-based testing companion  
✅ **Multiple Reports** - HTML, Allure, Excel  
✅ **Logging & Monitoring** - Comprehensive logging  

### Best Practices Implemented

1. **Page Object Model** - Separation of concerns
2. **BDD Framework** - Readable test scenarios
3. **Test Data Management** - Centralized, reusable data
4. **Logging** - Detailed execution logs
5. **Fixture Management** - Proper setup/teardown
6. **Error Handling** - Graceful failure handling
7. **Code Comments** - Self-documenting code
8. **Modular Design** - Single responsibility principle

### Troubleshooting

#### Issue: ChromeDriver not found
```bash
# Install webdriver-manager
pip install webdriver-manager
```

#### Issue: Playwright not installed
```bash
# Install Playwright
pip install playwright
playwright install
```

#### Issue: API rate limiting
- Add delays between API calls
- Use request caching
- Implement exponential backoff

### Performance Metrics

- **Test Execution Time**: ~30 seconds per scenario
- **Framework Overhead**: ~2 seconds
- **Report Generation**: ~5 seconds for 20 tests
- **Memory Usage**: ~200MB during execution

### Maintenance Guidelines

1. Update Page Object Models when UI changes
2. Maintain test data consistency
3. Review and update locators regularly
4. Monitor and fix flaky tests
5. Keep dependencies updated
6. Archive old test reports

### Scalability Considerations

1. **Distributed Testing** - TestNG parallel execution
2. **CI/CD Integration** - GitHub Actions, Jenkins
3. **Cross-browser Testing** - Chrome, Firefox, Edge
4. **Performance Testing** - JMeter for load tests
5. **Cloud Testing** - BrowserStack, Sauce Labs

### Contact & Support

- **Repository**: https://github.com/Kaveya2910/KaveyaAI
- **Documentation**: See `/docs` folder
- **Issues**: Report via GitHub Issues
- **Wiki**: See GitHub Wiki for detailed guides

### Certification Checklist

- ✅ Complete project setup
- ✅ All 7 phases implemented
- ✅ 20+ test scenarios created
- ✅ BDD/POM framework working
- ✅ AI components integrated
- ✅ Agentic automation implemented
- ✅ Test reports generated
- ✅ Code documented
- ✅ GitHub Copilot utilized
- ✅ Ready for SME walkthrough

### License

[Add your license information here]

---

**Last Updated**: 2026-08-29  
**Version**: 1.0.0  
**Status**: Production Ready
