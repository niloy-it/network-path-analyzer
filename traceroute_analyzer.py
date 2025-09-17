# traceroute_analyzer.py

import subprocess
import platform
import concurrent.futures
from datetime import datetime

# ==============================================================================
# TODO: Replace these placeholder IPs with the target IPs in your environment.
# ==============================================================================
IP_LIST = [
    "10.0.1.10",    # Example: A server in VPC-A
    "10.0.2.25",    # Example: A database in VPC-B
    "192.168.1.50", # Example: An on-premise device
    "172.16.10.20"  # Example: Another cloud resource
]

# The name of the file where the report will be saved.
OUTPUT_FILENAME = "traceroute_report.txt"

def run_traceroute(ip):
    """
    Executes the traceroute/tracert command for a given IP and returns the formatted output.
    """
    try:
        # Determine the command based on the operating system.
        if platform.system().lower() == "windows":
            # Use '-d' to prevent resolving addresses to hostnames for faster results.
            command = ["tracert", "-d", "-w", "1500", ip]
        else:
            # Use '-n' to prevent resolving addresses to hostnames.
            command = ["traceroute", "-n", ip]

        # Execute the command.
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding='utf-8',
            errors='ignore',
            timeout=180  # Max 3 minutes per trace.
        )

        # Format the output for the report.
        output = f"===============================================\n"
        output += f"  Traceroute Report for: {ip}\n"
        output += f"===============================================\n"
        if result.returncode == 0:
            output += result.stdout
        else:
            output += f"  Traceroute failed. Error:\n{result.stderr}\n{result.stdout}"
        
        return output

    except subprocess.TimeoutExpired:
        return f"--- Traceroute for {ip} timed out. ---\n"
    except Exception as e:
        return f"--- An unexpected error occurred for {ip}: {e} ---\n"


# === Main execution block ===
if __name__ == "__main__":
    print("Starting the network path analysis process...")
    print(f"Generating reports for {len(IP_LIST)} target IP(s).")
    print("This may take a few minutes. Please wait...")

    all_results = []
    # Use ThreadPoolExecutor to run traceroutes concurrently for speed.
    # max_workers=10 means up to 10 traces will run at the same time.
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        # Map the run_traceroute function to each IP in the list.
        results = executor.map(run_traceroute, IP_LIST)
        for result in results:
            all_results.append(result)

    # Write all results to the output file.
    try:
        with open(OUTPUT_FILENAME, "w", encoding="utf-8") as f:
            f.write(f"Comprehensive Network Path Report\n")
            f.write(f"Generated at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            for result in all_results:
                f.write(result + "\n")
        
        print("\n" + "="*50)
        print("Process complete!")
        print(f"Report successfully saved to '{OUTPUT_FILENAME}'")
        print("="*50)

    except Exception as e:
        print(f"\nAn error occurred while writing the report file: {e}")