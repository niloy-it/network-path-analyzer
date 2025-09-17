# Network-path-analyzer
A Python-based concurrent traceroute analyzer for AWS, hybrid and on-prem environments

# 🚀 Network Path Analyzer

A lightweight, concurrent `traceroute` utility in Python for analyzing network paths across AWS, hybrid cloud, and on-premise data centers.

This tool transforms network diagnostics from a manual, reactive task into an automated, proactive process, enabling engineers and researchers to gain deep visibility into their network infrastructure.

---

## ✨ Features

-   **Concurrent Execution:** Utilizes multithreading to trace multiple IPs simultaneously, drastically reducing the time required for large-scale analysis.
-   **Cross-Platform Compatibility:** Works seamlessly on **Windows (`tracert`)**, **Linux**, and **macOS (`traceroute`)**.
-   **Automated Reporting:** Generates a single, clean, timestamped report file with all traceroute outputs for easy review and historical comparison.
-   **Zero Dependencies:** Runs using only the Python standard library, making it highly portable.

---

## 🎯 Key Use Cases

This tool is designed for anyone who needs to understand and validate network connectivity at scale:

-   **Cloud & DevOps Engineers:** Validate AWS network configurations (VPC Peering, Transit Gateway, NACLs) after an Infrastructure-as-Code (IaC) deployment with Terraform or CloudFormation.
-   **Network Administrators:** Monitor the health and latency of hybrid cloud links like AWS Direct Connect or Site-to-Site VPNs by scheduling the script to run periodically.
-   **Academic Researchers:** Collect empirical data on network path stability, latency variance, and path churn in distributed systems for research projects.
-   **System Architects:** Make data-driven decisions during cloud migrations by baselining network performance between on-premise and cloud environments.

---

## ⚡ Quick Start

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/your-username/network-path-analyzer.git
    cd network-path-analyzer
    ```

2.  **Configure Target IPs**
    Open `traceroute_analyzer.py` in a text editor and replace the placeholder IPs in the `IP_LIST` with your own target destinations.
    ```python
    IP_LIST = [
        "10.0.1.10",    # Example: A server in VPC-A
        "192.168.1.50"  # Example: An on-premise device
    ]
    ```

3.  **Run the Script**
    ```bash
    python traceroute_analyzer.py
    ```

4.  **Review the Report**
    A new file named `traceroute_report.txt` will be created in the same directory, containing the full output.

---

## 📌 Example Output Snippet
