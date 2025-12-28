# Intelligent Bidirectional Calculator

A smart calculator that understands both words and numbers with arithmetic operations support.

## Features

1. **Bidirectional Conversion**
   - Numbers → Words: `123` → "one hundred twenty-three"
   - Words → Numbers: "two hundred fifty" → `250`

2. **Arithmetic Operations**
   - Supports mixed input: `200 + three hundred`
   - Basic operations: +, -, *, /, %, ^
   - Word-based operations: "plus", "minus", "times", "divided by"

3. **Spelling Correction**
   - Fixes typos: "thousend" → "thousand"
   - Fuzzy matching for number words

4. **Nigerian Currency Support**
   - Converts to Naira and Kobo
   - Supports both numeric and word formats

5. **History Tracking**
   - Stores all conversions
   - Search and filter functionality

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd abdulrahmanoutis-bi-directional-calculator
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python app.py
   ```

4. Open browser: `http://localhost:5000`

## Usage Examples

### Basic Conversion
- Input: `12345` → Words: "twelve thousand three hundred forty-five"
- Input: "five hundred naira" → Number: `500`

### Arithmetic Operations
- `200 + three hundred` → Result: `500`
- `one thousand minus five hundred` → Result: `500`
- `100 * 2.5` → Result: `250`
- `1000 divided by 4` → Result: `250`

### Mixed Input
- `two hundred plus 300 minus fifty` → Result: `450`
- `500 naira minus 200` → Result: `300 Naira`

## API Endpoints

- `POST /api/convert` - Main conversion endpoint
- `GET /api/history` - Get conversion history
- `POST /api/spell-check` - Check spelling of number words
- `GET /api/statistics` - Get usage statistics

## Project Structure

```
project/
├── app.py              # Main Flask application
├── config.py          # Configuration settings
├── models/            # Database models
│   └── history.py     # Conversion history model
├── routes/            # API routes
│   └── api_routes.py  # All API endpoints
├── services/          # Business logic
│   ├── calculator.py  # Arithmetic operations
│   ├── converter.py   # Bidirectional conversion
│   ├── spell_checker.py
│   └── validator.py
├── static/            # Static files (CSS, JS)
└── templates/         # HTML templates
```

## Testing

Run the test script:
```bash
python test_arithmetic.py
```

## Technologies Used

- **Backend**: Python, Flask
- **Libraries**: 
  - `num2words` - Number to words conversion
  - `word2number` - Words to number conversion
  - `fuzzywuzzy` - Spelling correction
- **Frontend**: HTML, CSS, JavaScript
- **Database**: SQLite

## License

This is a final year Computer Science project.
