import subprocess

# Function to check subdomains using httpx
def check_subdomains(input_file, output_file):
    """
    Reads subdomains from a file, checks their availability using httpx, and writes working subdomains to another file.

    Args:
        input_file (str): Path to the file containing subdomains.
        output_file (str): Path to the file to save working subdomains.
    """
    try:
        with open(input_file, "r") as infile:
            subdomains = infile.read().splitlines()

        with open(output_file, "w") as outfile:
            for subdomain in subdomains:
                try:
                    print(f"Checking {subdomain}...")
                    result = subprocess.run(["httpx", "-silent", "-status-code", "-no-color", "-title", "-body", "-u", subdomain], capture_output=True, text=True)
                    if result.returncode == 0 and result.stdout:
                        # Check if the response body contains the unwanted content
                        if "They're working on resolving the issue." not in result.stdout:
                            print(f"Working: {subdomain}")
                            outfile.write(subdomain + "\n")
                            outfile.flush()  # Ensure the result is written immediately
                        else:
                            print(f"Filtered: {subdomain} (contains unwanted content)")
                except Exception as e:
                    print(f"Error checking {subdomain}: {e}")

        print(f"Working subdomains saved to {output_file}")

    except Exception as e:
        print(f"An error occurred: {e}")

# Main function
def main():
    input_file = "subdomain.txt"  # Replace with your input file name
    output_file = "workingsubdomain.txt"  # Replace with your output file name

    print(f"Reading subdomains from {input_file} and checking availability...")
    check_subdomains(input_file, output_file)

if __name__ == "__main__":
    main()
