# Simple Info Tool

Simple Info Tool is a basic information gathering tool written in Python.

This tool was created as a small practical project to learn basic networking and information gathering concepts. It uses a simple menu that allows the user to collect basic information about the local device, domain names, and port numbers.

## Features

- Show the local device hostname and IP address
- Find the IP address of a domain name
- Find the service name related to a port number
- Display information about the tool

## Requirements

- Python 3
- Terminal or command line

## How to Run

Open the terminal inside the tool folder, then run:

```bash
python3 simple_tool.py

```
How to Use

After running the tool, the following menu will appear:
```text
       Malak  Info Tool 
1. Show my device name and IP
2. Find IP address for a website
3. Find service name by port number
4. About
5. Exit

```

Choose a number from the menu and press Enter.

Example 1: Find IP Address for a Website

Choose option 2, then enter a domain name:
```text
google.com

```
The tool will return the IP address of the domain.

Example 2: Find Service Name by Port Number

Choose option 3, then enter a port number:
```text
80

```
The tool will return:
http
Other examples:
22  -> ssh
443 -> https
Purpose

The purpose of this tool is educational. It helps beginners understand simple information gathering concepts, such as hostname, IP address, domain name resolution, port numbers, and common network services.

Notes

This tool is simple and made for learning only. It does not perform advanced scanning or attacks.

Author

Malak Nashwan
