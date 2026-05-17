#!/bin/bash

echo "Enter username:"
read user

while true
do
    if who | grep -w "$user" > /dev/null
    then
        echo "User '$user' is currently logged in."
        exit 0
    else
        echo "User '$user' is NOT logged in."
        echo "Checking again in 30 seconds..."
        sleep 30
    fi
done
