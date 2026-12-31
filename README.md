##IP Scanner##

A small Python tool that finds devices on a private network and checks a few common ports on each one.

Features

Ping sweep using 10 threads
Checks ports 22 (SSH), 23 (Telnet), 80 (HTTP), 443 (HTTPS) and 445 (SMB)
Refuses to scan networks that are not private

Requirements

Windows (it uses ping -n and the oem encoding)
Python 3 (developed on 3.15)
No third-party packages

Usage

python IPscan.py
Enter the network address, not a host address. For example, 192.168.1.100/29 raises an error.

Limitations

Devices that block ping will not be found
Only the five ports above are checked
Invalid input is not handled yet

What I Learned

How /29 splits addresses into groups of 8
Running system commands with subprocess
Fixing a decoding error caused by ping output on Chinese Windows
Speeding up pings with ThreadPoolExecutor
Testing ports with socket.connect_ex, where 0 means the connection succeeded

AI Usage

I used Claude as a tutor. 
It explained concepts, gave hints and small examples, and helped me find bugs.
I built the main program step by step. This README was drafted by Claude.

Disclaimer

Only scan networks you own or have permission to test.
