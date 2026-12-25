# Existing vulnerability CVSS scores 
vulnerabilities = [9.8, 7.5, 5.3, 2.1]

# Display original list 
print("Original Vulnerabilities:", vulnerabilities)

# Add a newly discovered vulnerability 
vulnerabilities.append(8.5) 

# Display updated list
print("Updated Vulnerabilities:", vulnerabilities)

# Remove a remediated vulnerability
vulnerabilities.remove(2.1)

print("After Remediation:", vulnerabilities)

# Remove vulnerability by index 
removed_score = vulnerabilities.pop(1)  # Removes the second element (7.5)b

print("Removed Vulnerability Score:", removed_score)
print("Remaining Vulnerabilities:", vulnerabilities)
print("Total Vulnerabilities:", len(vulnerabilities))

# Sort Vulnerabilities in ascending order
vulnerabilities.sort()
print("Ascending Order:", vulnerabilities)
      
# Sort Vulnerabilities in descending order)
vulnerabilities.sort(reverse=True)
print("Descending Order:", vulnerabilities)

# Calculate vulnerability statistics 

highest_score = max(vulnerabilities)
lowest_score = min(vulnerabilities)
total_vulnerabilities = len(vulnerabilities)
average_score = sum(vulnerabilities) / len(vulnerabilities)

# Display vulnerability statistics
print("Highest CVSS Score:", highest_score)
print("Lowest CVSS Score:", lowest_score)
print("Total Vulnerabilities:", total_vulnerabilities)
print("Average CVSS Score:", round(average_score, 2))
