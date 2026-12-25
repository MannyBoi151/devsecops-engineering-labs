# Simulated vulnerability scan finding
vulnerability = {
    "cve_id": "CVE-2021-44228",
    "cvss_score": 10.0,
    "severity": "Critical",
    "host": "192.168.1.10",
    "application": "Apache Log4j",
    "status": "Open",
    "remediated": False
}

# Display vulnerability information
# print(vulnerability)

# Access individual vulnerability attributes
print("CVE ID:", vulnerability["cve_id"])
print("CVSS Score:", vulnerability["cvss_score"])
print("Severity:", vulnerability["severity"])
print("Affected Host:", vulnerability["host"])
print("Remediation Status:", vulnerability["status"])

# Retrieve vulnerability attributes using get()
print("Application:", vulnerability.get("application"))
print("Remediated:", vulnerability.get("remediated"))

# Handle missing vulnerability attributes
print("Operating System:", vulnerability.get("os", "Unknown"))
print("Affected Port:", vulnerability.get("port", "Not Reported"))

# Update vulnerability remediation status
vulnerability["status"] = "Remediated"
vulnerability["remediated"] = True

print("Updated Status:", vulnerability["status"])
print("Remediated:", vulnerability["remediated"])

# Add additional vulnerability information
vulnerability["port"] = 443
vulnerability["protocol"] = "TCP"
vulnerability["assigned_to"] = "System Administrator"

print("Updated Vulnerability:", vulnerability)

# Update vulnerability tracking information
vulnerability.update({
    "status": "Pending Validation",
    "remediated": False,
    "validation_required": True
})

print("Updated Vulnerability:", vulnerability)

# Remove a specific dictionary entry 
del vulnerability["assigned_to"]

print("Updated Vulnerability:", vulnerability)

# Remove a dictonary entry and capture its value 

removed_port = vulnerability.pop("port")

print ("Removed Port:", removed_port)
print("Updated Vulnerability:", vulnerability)

# Safely remove a missiong dictionary entry using
removed_os = vulnerability.pop("os", "Not Reported")

print("Removed Operating System:", removed_os)

# Create a temorary dictionary 
temporary_finding = {
    "cve_id": "CVE-2021-44228",
    "status": "Open",
}

# Remove all entries from the temporary dictionary
temporary_finding.clear()

print("Temporary Finding:", temporary_finding)

# Display the remaining number of vulnerability attributes
print("Vulnerability Attributes:", len(vulnerability))