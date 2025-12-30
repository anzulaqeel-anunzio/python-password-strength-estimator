# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import argparse
import sys
import os
import getpass

# Add current dir to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from estimator.core import PasswordEstimator

def main():
    parser = argparse.ArgumentParser(description="Password Strength Estimator")
    parser.add_argument("password", help="Password to check (optional, will prompt if empty)", nargs='?')
    
    args = parser.parse_args()
    password = args.password
    
    if not password:
        try:
            password = getpass.getpass("Enter password to check: ")
        except:
            print("Error reading password.")
            sys.exit(1)
            
    if not password:
        print("Empty password is... very weak.")
        sys.exit(0)
        
    result = PasswordEstimator.estimate(password)
    
    print("\n--- Strength Report ---")
    print(f"Length:  {result['length']}")
    print(f"Entropy: {result['entropy']} bits")
    print(f"Rating:  {result['rating']}")
    print("-----------------------")

if __name__ == "__main__":
    main()

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
