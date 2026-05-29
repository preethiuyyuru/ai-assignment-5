# Bayesian Network Example
# Disease Diagnosis System

print("BAYESIAN NETWORK - DISEASE DIAGNOSIS")
print()

fever = input("Do you have fever? (yes/no): ").lower()
cough = input("Do you have cough? (yes/no): ").lower()

if fever == "yes" and cough == "yes":
    probability = 0.8

elif fever == "yes" and cough == "no":
    probability = 0.5

elif fever == "no" and cough == "yes":
    probability = 0.3

else:
    probability = 0.1

print("\nInference Result")
print("Probability of Flu =", probability)