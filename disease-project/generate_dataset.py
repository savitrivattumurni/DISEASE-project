import csv
import random

with open("dataset.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "fever", "cough", "headache", "fatigue",
        "sore_throat", "body_pain", "disease"
    ])

    for _ in range(100000):

        fever = random.randint(0,1)
        cough = random.randint(0,1)
        headache = random.randint(0,1)
        fatigue = random.randint(0,1)
        sore_throat = random.randint(0,1)
        body_pain = random.randint(0,1)

        if fever==0 and cough==0 and headache==0 and fatigue==0 and sore_throat==0 and body_pain==0:
            disease = "Healthy"

        elif fever==1 and cough==1 and body_pain==1:
            disease = "Flu"

        elif cough==1 and sore_throat==1 and fever==0:
            disease = "Cold"

        elif headache==1 and sore_throat==1 and fever==0:
            disease = "Allergy"

        else:
            disease = "Viral"

        writer.writerow([
            fever, cough, headache, fatigue,
            sore_throat, body_pain, disease
        ])

print("✅ Dataset generated!")