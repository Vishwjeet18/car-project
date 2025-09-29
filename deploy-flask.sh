#!/bin/bash
# Install Python3, pip, and Flask
sudo yum update -y
sudo yum install -y python3 git
python3 -m pip install --upgrade pip
pip3 install flask

# Clone the app repo (replace with your repo if needed)
cd /home/ec2-user
if [ ! -d car-marker-flask ]; then
  git clone https://github.com/Vishwjeet18/car-marker-flask.git
fi
cd car-marker-flask/car\ seller
pip3 install -r requirements.txt

# Run the Flask app in the background
nohup python3 app.py &
