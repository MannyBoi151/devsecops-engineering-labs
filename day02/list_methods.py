# Existing vulnerability CVSS scores 
vulerabilities = [9.8, 7.5, 5.3, 2.1]

# Display original list 
print("Original Vulnerabilities:", vulerabilities)

# Add a newly discovered vulnerability 
vulerabilities.append(8.5) 

# Display updated list
print("Updated Vulnerabilities:", vulerabilities)

# Remove a remediated vulnerability
vulerabilities.remove(2.1)

print("After Remediation:", vulerabilities)

# Remove vulnerability by index 
removed_score = vulerabilities.pop(1)  # Removes the second element (7.5)b

print("Removed Vulnerability Score:", removed_score)
print("Remaining Vulnerabilities:", vulerabilities)
print("Total Vulnerabilities:", len(vulerabilities))