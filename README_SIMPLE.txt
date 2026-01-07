========================================
  Bazi Fortune Telling Web App
  Quick Start Guide
========================================

STEP 1: Install Dependencies
------------------------------
Double click: INSTALL.BAT

Or manual install:
  pip install Flask flask-cors anthropic lunar-python


STEP 2: Set API Key
------------------------------
Open CMD and run:
  set ZHIPU_API_KEY=your-api-key

Get API Key from: https://open.bigmodel.cn/


STEP 3: Start App
------------------------------
Double click: START.BAT

Or manual start:
  python app.py


STEP 4: Open Browser
------------------------------
Visit: http://localhost:5000


TESTING
------------------------------
Double click: TEST.BAT

Or manual test:
  python test_full.py


TROUBLESHOOTING
------------------------------

Q: "Python is not recognized"
A: Install Python 3.8+ from python.org

Q: "pip install failed"
A: Use China mirror:
   pip install Flask flask-cors anthropic lunar-python -i https://pypi.tuna.tsinghua.edu.cn/simple

Q: "ZHIPU_API_KEY not set"
A: Run in CMD:
   set ZHIPU_API_KEY=your-key

Q: Port 5000 occupied
A: Change port in app.py line 196:
   app.run(host='0.0.0.0', port=5001, debug=True)

Q: Chinese characters garbled
A: Use START.BAT (English version)


FILE LIST
------------------------------
INSTALL.BAT    - Install dependencies
START.BAT      - Start application
TEST.BAT       - Run tests
app.py         - Main Flask application
test_full.py   - Test script
requirements.txt - Python dependencies


DOCUMENTATION
------------------------------
README.md              - Full documentation
setup_guide.md         - Detailed setup guide
PROJECT_SUMMARY.md     - Project summary


IMPORTANT NOTES
------------------------------
- Set ZHIPU_API_KEY every time you open new CMD
- Don't share your API Key with others
- This app is for learning and entertainment only
- Fortune telling is for reference only

========================================
Project Location:
C:\D\CAIE_tool\MyAIProduct\zhouyi\

Enjoy! 
========================================
