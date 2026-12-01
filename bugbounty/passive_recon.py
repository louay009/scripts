import subprocess

# Function to perform nslookup
def perform_nslookup(domain):
    """
    Resolves the domain's IP address using nslookup.

    Args:
        domain (str): The target domain.

    Returns:
        str: The nslookup output.
    """
    try:
        result = subprocess.run(["nslookup", domain], capture_output=True, text=True)
        if result.returncode == 0:
            return result.stdout
        else:
            print(f"nslookup error: {result.stderr}")
            return ""
    except Exception as e:
        print(f"An error occurred while running nslookup: {e}")
        return ""

# Function to perform whois lookup
def perform_whois(domain):
    """
    Fetches domain registration details using whois.

    Args:
        domain (str): The target domain.

    Returns:
        str: The whois output.
    """
    try:
        result = subprocess.run(["whois", domain], capture_output=True, text=True)
        if result.returncode == 0:
            return result.stdout
        else:
            print(f"whois error: {result.stderr}")
            return ""
    except Exception as e:
        print(f"An error occurred while running whois: {e}")
        return ""

# Function to perform reconnaissance using theHarvester
def perform_theharvester(domain, source="all"):
    """
    Gathers subdomain information using theHarvester.

    Args:
        domain (str): The target domain.
        source (str): The source to use (default is "all").

    Returns:
        str: The theHarvester output.
    """
    try:
        result = subprocess.run(["theHarvester", "-d", domain, "-b", source], capture_output=True, text=True)
        if result.returncode == 0:
            return result.stdout
        else:
            print(f"theHarvester error: {result.stderr}")
            return ""
    except Exception as e:
        print(f"An error occurred while running theHarvester: {e}")
        return ""

# Main function for passive reconnaissance
def main():
    target_domain = "ra.m-pesa.com"  # Replace with your target domain
    print(f"Performing passive reconnaissance for {target_domain}...")

    # Perform nslookup
    nslookup_output = perform_nslookup(target_domain)
    print("\n[nslookup Output]\n", nslookup_output)

    # Perform whois lookup
    whois_output = perform_whois(target_domain)
    print("\n[whois Output]\n", whois_output)

    # Perform theHarvester reconnaissance
    theharvester_output = perform_theharvester(target_domain)
    print("\n[theHarvester Output]\n", theharvester_output)

    # Save passive reconnaissance results to a file
    passive_output_file = "passive_reconnaissance.txt"
    try:
        with open(passive_output_file, "w") as f:
            f.write("[nslookup Output]\n" + nslookup_output + "\n")
            f.write("[whois Output]\n" + whois_output + "\n")
            f.write("[theHarvester Output]\n" + theharvester_output + "\n")
        print(f"Passive reconnaissance results saved to {passive_output_file}")
    except Exception as e:
        print(f"An error occurred while saving passive reconnaissance results: {e}")

if __name__ == "__main__":
    main()
