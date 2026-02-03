# Python Firewall Project

## Overview
A Python-based network security project focused on building firewall capabilities, IP filtering, and traffic monitoring tools. This project demonstrates fundamental cybersecurity concepts including packet inspection, rule-based filtering, and network access control.

## Current Features

### IP-Based Firewall (Completed)
- **Rule-based IP filtering**: Blocks specific IP addresses based on predefined rules
- **Action determination**: Returns "block" or "allow" actions for incoming traffic
- **Random IP generation**: Simulates network traffic for testing firewall rules
- **Dictionary-based rule storage**: Efficient lookup and matching of blocked IPs

### How It Works
The firewall script:
1. Generates random IP addresses to simulate network traffic
2. Checks each IP against a dictionary of firewall rules
3. Returns the appropriate action (block/allow) based on matches
4. Logs all traffic with corresponding actions and random identifiers

## Project Structure
```
firewall-project/
├── firewall.py          # Main firewall implementation
└── README.md            # Project documentation
```

## Installation & Setup

### Prerequisites
- Python 3.11 or higher
- VS Code (optional, for development)

### Running the Script
```bash
# Clone the repository
git clone https://github.com/yourusername/firewall-project.git
cd firewall-project

# Run the firewall
python firewall.py
```

## Usage Example
```python
# Define firewall rules
firewall_rules = {
    "192.168.1.1": "block",
    "192.168.1.4": "block",
    "192.168.1.9": "block",
    "192.168.1.13": "block",
    "192.168.1.16": "block",
    "192.168.1.19": "block",
}

# Check an IP address
action = check_firewall_rules("192.168.1.5", firewall_rules)
print(f"Action: {action}")  # Output: allow
```

## Planned Features (Coming Soon)

### DOS Blocker
- Rate limiting implementation
- Traffic threshold detection
- Automatic IP blacklisting for suspicious activity
- Connection tracking and monitoring

### Mini Firewall
- Port-based filtering
- Protocol-specific rules (TCP/UDP/ICMP)
- Stateful packet inspection
- Real-time network monitoring
- Logging and alerting system

## Learning Objectives
This project is part of my cybersecurity skill development, focusing on:
- Network security fundamentals
- Python scripting for security automation
- Firewall rule implementation
- Traffic analysis and filtering
- Defensive security concepts

## Technical Skills Demonstrated
- Python programming
- Network protocols and addressing
- Security policy implementation
- Dictionary data structures
- Function-based architecture

## Progress Log

### February 2, 2026
- Initial project setup in VS Code
- Implemented basic IP filtering logic
- Created rule-based firewall function
- Added random IP generation for testing
- Tested blocking functionality with 6 blocked IPs
- Documented project in README

## Future Enhancements
- Add packet capture capabilities using Scapy
- Implement logging to file
- Create configuration file for rules
- Add command-line arguments
- Build GUI for rule management
- Integration with Windows Firewall API

## Contributing
This is a personal learning project, but feedback and suggestions are welcome!

## License
MIT License

## Author
Tim - SOC Analyst | Cybersecurity Enthusiast

## Acknowledgments
- Tutorial series: "Python Cybersecurity for Beginners: Firewall Part 1 - Simulation"
- Python documentation
- Cybersecurity homelab projects

---
*This project is part of my ongoing cybersecurity portfolio development. Check out my other projects for more security automation and analysis work.*
