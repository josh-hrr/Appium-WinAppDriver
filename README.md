## Installation


1. Download and install WinAppDriver from the official docs: https://github.com/microsoft/WinAppDriver

2. Install appium, run:
npm i -g appium@latest

3. Install the appium windows driver:
- Install by running the command:
appium driver install windows

- Check if already installed:
appium driver list --installed

4. Initiate a python venv
python -m venv env

5. Activate the python env
source env/Scripts/activate

6. Install Appium-Python-Client
pip install Appium-Python-Client

7. Start the servers

- appium -p 4725
- Execute the WinAppDriver

Note: install inspector