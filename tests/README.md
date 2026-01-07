# Tests Directory

This directory contains all test scripts and test data for the Bazi Fortune Telling application.

## Test Files

### test_full.py
Complete integration test that verifies:
- Bazi calculation module
- LLM analysis module (with Anthropic SDK)
- Environment variable configuration
- API key validation

## Running Tests

### Run all tests
```bash
cd C:\D\CAIE_tool\MyAIProduct\zhouyi
python tests/test_full.py
```

### Run specific test
```bash
python tests/test_full.py
```

## Test Data

Test data is included in the test files themselves. Each test uses sample birth dates to verify the calculation accuracy.

## Test Coverage

- ✅ Bazi calculation (lunar-python integration)
- ✅ LLM analysis (Anthropic SDK + ZhipuAI)
- ✅ Error handling
- ✅ Input validation

## Adding New Tests

To add new tests:
1. Create a new test file in this directory
2. Name it descriptively (e.g., `test_bazi_accuracy.py`)
3. Follow the existing test structure
4. Update this README

## Notes

- All tests require `ZHIPU_API_KEY` environment variable to be set
- LLM tests will consume API quota
- Test logs are saved to `../logs/` directory
