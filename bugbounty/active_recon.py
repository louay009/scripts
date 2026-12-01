import subprocess

# Function to enumerate subdomains using Amass
def enumerate_subdomains_amass(domain, verbose=False):
    """
    Enumerates subdomains for a given domain using Amass.

    Args:
        domain (str): The target domain to enumerate subdomains for.
        verbose (bool): Enable verbose output. Defaults to False.

    Returns:
        list: A list of discovered subdomains.
    """
    try:
        command = ["amass", "enum", "-d", domain]
        if verbose:
            command.append("-v")

        print(f"Running Amass with command: {' '.join(command)}")
        result = subprocess.run(command, capture_output=True, text=True, timeout=300)  # 5-minute timeout
        if result.returncode == 0:
            print("Amass completed successfully.")
            return result.stdout.splitlines()
        else:
            print(f"Amass error: {result.stderr}")
            return []
    except subprocess.TimeoutExpired:
        print("Amass timed out.")
        return []
    except Exception as e:
        print(f"An error occurred while running Amass: {e}")
        return []

# Unified function to use Amass
def enumerate_subdomains_combined(domain, output_file=None, verbose=False):
    """
    Enumerates subdomains using Amass.

    Args:
        domain (str): The target domain to enumerate subdomains for.
        output_file (str, optional): File to save the results. Defaults to None.
        verbose (bool): Enable verbose output. Defaults to False.

    Returns:
        list: A list of unique discovered subdomains.
    """
    print("Starting Amass enumeration...")
    amass_results = enumerate_subdomains_amass(domain, verbose)

    # Save to file if specified
    if output_file:
        try:
            with open(output_file, "w") as f:
                f.write("\n".join(amass_results))
            print(f"Results saved to {output_file}")
        except Exception as e:
            print(f"An error occurred while saving results: {e}")

    return amass_results

# Main function for active reconnaissance
def main():
    target_domain = "myfitnesspal.com"  # Replace with your target domain
    output_file = "combined_subdomains.txt"  # Replace with your desired output file name
    verbose = True  # Enable verbose mode

    print(f"Enumerating subdomains for {target_domain} using Amass...")
    results = enumerate_subdomains_combined(target_domain, output_file, verbose)

    if results:
        print(f"Discovered {len(results)} unique subdomains:")
        for subdomain in results:
            print(subdomain)
    else:
        print("No subdomains found.")

if __name__ == "__main__":
    main()
