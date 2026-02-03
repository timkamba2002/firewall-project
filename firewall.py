import random #import random module to generate random Ip addresses

def generate_random_ip():                            
    return f"192.168.1.{random.randint(0,20)}"   #IP function to generate the IP's 

"""
Defines firewall rules function
Takes IP address & dictionary of rules as arguments 
Will check each time if each of the IP addresses matches the given rules 
Then it will return the corresponding action

"""

def check_firewall_rules(ip, rules):           
    for rules_ip, action in rules.items():
        if ip == rules_ip:
            return action
    return"allow"
    
"""
Define main function which contains core logic of the Script
First the dictionary firewall rules are defined with predefined rules 
Ip that we wish to block is matched with the action
"""

def main():
    firewall_rules = {
        "192.168.1.1": "block",
        "192.168.1.4": "block",
        "192.168.1.9": "block",
        "192.168.1.13": "block",
        "192.168.1.16": "block",
        "192.168.1.19": "block",

    }

    """
    Stimulate network traffic by generating 12 random Ip addresses 
    & checking them against the firewall rules 
    then print the IP address and the corresponding action
    """

    for _ in range(12):
        ip_address =  generate_random_ip()
        action = check_firewall_rules(ip_address, firewall_rules)
        random_number = random.randint(0, 9999)
        print(f"IP: {ip_address}, Action: {action}, Random: {random_number}")

if __name__ == "__main__": #Call the main guard which ensures our function runs once the script is executed 
    main()