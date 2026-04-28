import os
import csv
from datetime import datetime

JOB_DIR = "input_jobs"
RESUME_DIR = "input_resumes"
KB_DIR = "input_kb"
OUTPUT_DIR = "outputs"
TRACKER_DIR = "tracker"

KEYWORDS = [
      "python", "machine learning", "deep learning", "nlp",
      "sql", "database", "api", "fastapi",
      "tensorflow", "pytorch",
      "pandas", "numpy", "opencv",
      "docker", "aws",
      "git", "github",
      "communication", "problem solving"
]

def ensure_folders():
    for folder in [JOB_DIR, RESUME_DIR, KB_DIR, OUTPUT_DIR, TRACKER_DIR]:
        os.makedirs(folder, exist_ok=True)

def read_text_files(folder):
    combined_text = ""
    file_count = 0

    for filename in os.listdir(folder):
        if filename.lower().endswith(".txt"):
            path = os.path.join(folder, filename)
            with open(path, "r", encoding="utf-8") as file:
                combined_text += f"\n\n--- FILE: {filename} ---\n"
                combined_text += file.read()
                file_count += 1

    return combined_text, file_count

def save_text(path, content):
    with open(path, "w", encoding="utf-8") as file:
        file.write(content)

def extract_keywords(text):
    text_lower = text.lower()
    found = []

    for keyword in KEYWORDS:
        if keyword in text_lower:
            found.append(keyword)

    return found

def compare_skills(job_skills, resume_skills):
    matched = [skill for skill in job_skills if skill in resume_skills]
    missing = [skill for skill in job_skills if skill not in resume_skills]

    score = 0
    if len(job_skills) > 0:
        score = round((len(matched) / len(job_skills)) * 100, 2)

    return matched, missing, score

def generate_job_analysis(job_text, job_skills):
    report = "Job Analysis Report\n===================\n\n"
    report += "Skills found in job posters:\n"

    for skill in job_skills:
        report += f"- {skill}\n"

    return report

def generate_skill_gap_report(job_skills, resume_skills, matched, missing, score):
    report = "Skill Gap Report\n================\n\n"
    report += f"Match Score: {score}%\n\n"

    report += "Matched Skills:\n"
    for skill in matched:
        report += f"- {skill}\n"

    report += "\nMissing Skills:\n"
    for skill in missing:
        report += f"- {skill}\n"

    return report

def generate_resume_suggestions(job_skills, missing):
    output = "Tailored Resume Suggestions\n===========================\n\n"
    output += "Improve your resume based on job requirements:\n"

    for skill in job_skills:
        output += f"- Add experience related to {skill}\n"

    output += "\nSuggested resume bullets:\n"
    output += "- Developed Python-based projects\n"
    output += "- Used GitHub for version control\n"
    output += "- Applied problem-solving in projects\n"

    if len(missing) > 0:
        output += "\nSkills to improve:\n"
        for skill in missing:
            output += f"- {skill}\n"

    return output

def generate_interview_questions(job_skills, kb_text):
    questions = "Interview Questions\n===================\n\n"

    questions += "Technical Questions:\n"
    for skill in job_skills:
        questions += f"- Explain {skill}\n"
        questions += f"- How did you use {skill} in a project?\n"

    questions += "\nHR Questions:\n"
    questions += "- Tell me about yourself\n"
    questions += "- Why this role?\n"
    questions += "- What are your strengths?\n"

    questions += "\nFrom Knowledge Base:\n"
    kb_lines = kb_text.split("\n")

    for line in kb_lines[:10]:
        if line.strip() != "":
            questions += f"- Explain: {line}\n"

    return questions

def create_tracker():
    path = os.path.join(TRACKER_DIR, "applications.csv")

    if not os.path.exists(path):
        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow([
                "application_id", "company", "role", "source", "status",
                "applied_date", "interview_date", "follow_up_date", "next_action", "notes"
            ])

            writer.writerow([
                "APP-001", "Sample Company", "AI Intern", "LinkedIn",
                "Not Applied", "", "", "", "Apply soon", "Sample entry"
            ])

    return path

def generate_reminders():
    tracker_path = os.path.join(TRACKER_DIR, "applications.csv")
    reminders = "Reminders\n==========\n\n"

    if not os.path.exists(tracker_path):
        return "No tracker file found."

    with open(tracker_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            status = row["status"]
            company = row["company"]
            role = row["role"]

            if status == "Not Applied":
                reminders += f"- Apply for {role} at {company}\n"
            elif status == "Applied":
                reminders += f"- Follow up with {company}\n"
            elif status == "Interview Scheduled":
                reminders += f"- Prepare for interview at {company}\n"

    return reminders

def run_agent():
    ensure_folders()

    job_text, job_count = read_text_files(JOB_DIR)
    resume_text, resume_count = read_text_files(RESUME_DIR)
    kb_text, kb_count = read_text_files(KB_DIR)

    if job_count == 0 or resume_count == 0 or kb_count == 0:
        print("Add .txt files in input folders first!")
        return

    job_skills = extract_keywords(job_text)
    resume_skills = extract_keywords(resume_text)

    matched, missing, score = compare_skills(job_skills, resume_skills)

    job_report = generate_job_analysis(job_text, job_skills)
    gap_report = generate_skill_gap_report(job_skills, resume_skills, matched, missing, score)
    resume_suggestions = generate_resume_suggestions(job_skills, missing)
    interview_questions = generate_interview_questions(job_skills, kb_text)

    create_tracker()
    reminders = generate_reminders()

    final_report = "Final Report\n============\n\n"
    final_report += job_report + "\n"
    final_report += gap_report + "\n"
    final_report += resume_suggestions + "\n"
    final_report += interview_questions + "\n"
    final_report += reminders

    save_text(os.path.join(OUTPUT_DIR, "job_analysis_report.txt"), job_report)
    save_text(os.path.join(OUTPUT_DIR, "skill_gap_report.txt"), gap_report)
    save_text(os.path.join(OUTPUT_DIR, "tailored_resume_suggestions.txt"), resume_suggestions)
    save_text(os.path.join(OUTPUT_DIR, "interview_questions.txt"), interview_questions)
    save_text(os.path.join(OUTPUT_DIR, "final_agent_report.txt"), final_report)
    save_text(os.path.join(TRACKER_DIR, "reminders.txt"), reminders)

    print("✅ Agent ran successfully!")
    print(f"Match Score: {score}%")

if __name__ == "__main__":
    run_agent()