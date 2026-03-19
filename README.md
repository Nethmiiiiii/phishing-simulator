# Phishing Simulator

A Flask-based web application designed for educational purposes to simulate phishing attacks and demonstrate cybersecurity awareness training.

## Features

- Web-based phishing landing page simulation
- Email sending functionality for simulation campaigns
- Click tracking and logging
- Results dashboard
- Configurable settings

## Installation

1. Clone this repository:
   ```
   git clone <repository-url>
   cd phishing-simulator
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows: `venv\Scripts\activate`
   - On macOS/Linux: `source venv/bin/activate`

4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

5. Configure the application:
   - Copy `config.example.py` to `config.py`
   - Edit `config.py` with your settings (email credentials, etc.)

## Usage

1. Run the application:
   ```
   python app.py
   ```

2. Access the application at `http://localhost:5000`

3. Use the web interface to:
   - View the phishing landing page
   - Send simulation emails
   - Monitor click results in the logs

## Configuration

Edit `config.py` to customize:
- Email server settings
- Phishing page content
- Logging preferences

## Files Structure

- `app.py`: Main Flask application
- `send_email.py`: Email sending functionality
- `config.py`: Configuration settings
- `templates/`: HTML templates
- `static/`: CSS and static assets
- `logs/`: Click tracking data

## Disclaimer

This tool is intended for educational and training purposes only. Use responsibly and in compliance with applicable laws and regulations. Do not use for malicious purposes.

## Author

Nethmi Kariyawasam