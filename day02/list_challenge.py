# Existing vulnerability scan results 
vulnerabilities = [9.8, 7.5, 4.3, 2.1, 6.5, 8.8] 

# Display original list
print("Original Vulnerabilities:", vulnerabilities)

# Add a newly discovered vulnerability
vulnerabilities.append(9.1) 

vulnerabilities.remove(4.3)  # Remove a remediated vulnerability

print("After Remediation:", vulnerabilities)

vulnerabilities.pop(2)  # Remove vulnerability by index (2)

vulnerabilities.sort(reverse=True)  # Sort Vulnerabilities in ascending order
print("Descending Order:", vulnerabilities)

print("Total Vulnerabilities:", len(vulnerabilities))

print("Highest CVSS Score:", max(vulnerabilities))
print("Lowest CVSS Score:", min(vulnerabilities)) 
print("Average CVSS Score:", sum(vulnerabilities) / len(vulnerabilities), round(sum(vulnerabilities) / len(vulnerabilities), 2))
