# resumes as list of strings
resumes = [
    "Alice Johnson, alice.j@email.com, Python, SQL, 2 years",
    "Bob Martin, bob.m@email.com, JavaScript, React, 4 years",
    "Carol White, carol.w@email.com, Python, Django, 3 years",
    "David Lee, david.l@email.com, Java, Spring, 5 years",
    "Eva Brown, eva.b@email.com, Python, Flask, 1 year",
    "Eva Brown, eva.b@email.com, Python, Flask, 1 year"
]

# extract data and store in dictionary format
extracted_data = []
for resume in resumes:
    name, email, *skills, experience = resume.split(", ")
    extracted_data.append({
        "name": name,
        "email": email,
        "skills": skills,
        "experience": experience
    })

# identify unique skills using set
unique_skills = set()
for data in extracted_data:
    unique_skills.update(data["skills"])

# define required skills using tuple
required_skills = ("Python", "SQL", "Django")

# match candidates
matched_candidates = []
for data in extracted_data:
    if any(skill in data["skills"] for skill in required_skills):
        matched_candidates.append(data["name"])
print("Matched candidates:", matched_candidates)

# ranking candidates
matching_scores = []
for data in extracted_data:
    score = sum(1 for skill in required_skills if skill in data["skills"])
    matching_scores.append((data["name"], score))
matching_scores.sort(key=lambda x: x[1], reverse=True)
print("Candidates ranked:")
for name, score in matching_scores:
    print(f"{name}: {score}")

# detect duplicates
duplicate_resumes = set()
for resume in resumes:
    if resume in duplicate_resumes:
        print(f"Duplicate resume found: {resume}")
    else:
        duplicate_resumes.add(resume)