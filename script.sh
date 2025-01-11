#!/bin/bash

# Print a message to show the beginning of the scrip

echo "Hello ! Installing some libraries for PyGObject, the graphical library"


# Installing build dependancies and GTK

sudo apt install libgirepository-1.0-dev gcc libcairo2-dev pkg-config python3-dev gir1.2-gtk-4.0

# Creating a virtual environment 
python3 -m venv .agon-env

# Switch to it
source .agon-env/bin/activate

# Installing the required packages
pip3 install -r requirements.txt
