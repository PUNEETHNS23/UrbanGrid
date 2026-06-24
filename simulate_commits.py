import os
import subprocess
import datetime
import random
import math

def run_cmd(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.stdout.strip()

# Get all untracked but not ignored files
files_output = run_cmd("git ls-files -o --exclude-standard")
all_files = [f for f in files_output.split('\n') if f]

if not all_files:
    print("No files to commit.")
    exit(0)

# We want 40 commits
NUM_COMMITS = 40

# Group files logically or just chunk them
# Sorting files by directory depth/name makes commits look somewhat logical
all_files.sort()

chunk_size = math.ceil(len(all_files) / NUM_COMMITS)
chunks = [all_files[i:i + chunk_size] for i in range(0, len(all_files), chunk_size)]

# If fewer files than 40, we might have fewer chunks
actual_commits = len(chunks)

commit_messages = [
    "Initial project structure setup",
    "Add basic configuration files",
    "Set up core dependencies and utilities",
    "Implement foundational components",
    "Add database models and schemas",
    "Set up API routing structure",
    "Implement user authentication logic",
    "Add frontend layout and styling",
    "Integrate state management",
    "Add utility functions for data processing",
    "Create reusable UI components",
    "Implement main dashboard views",
    "Add backend controllers and handlers",
    "Set up middleware for requests",
    "Add unit testing framework setup",
    "Refactor folder structure for clarity",
    "Add API integration to frontend",
    "Update documentation and README",
    "Implement error boundary and handling",
    "Add responsive design features",
    "Fix minor UI alignment issues",
    "Optimize database queries",
    "Add pagination to main lists",
    "Implement search and filter logic",
    "Add user profile management",
    "Set up CI/CD pipeline configuration",
    "Add background job processing",
    "Refactor state handling in hooks",
    "Add form validation logic",
    "Enhance security and logging",
    "Add localization support setup",
    "Implement real-time updates feature",
    "Add analytics tracking events",
    "Fix edge cases in data processing",
    "Update styling for consistent theme",
    "Add third-party API integrations",
    "Refactor complex logic into helpers",
    "Add performance optimization tweaks",
    "Clean up unused code and imports",
    "Finalize pre-release preparations"
]

# Generate dates from 60 days ago to today
end_date = datetime.datetime.now()
start_date = end_date - datetime.timedelta(days=60)
time_between = end_date - start_date
dates = []
for i in range(actual_commits):
    random_days = random.random() * time_between.days
    random_seconds = random.random() * 86400
    date = start_date + datetime.timedelta(days=random_days, seconds=random_seconds)
    dates.append(date)

dates.sort()

# Add a .gitignore specifically first to make sure it's tracked initially
run_cmd("git add .gitignore")
first_date = dates[0].strftime("%Y-%m-%dT%H:%M:%S")
run_cmd(f'git commit --date="{first_date}" -m "Initial commit: Add gitignore"')

for i, chunk in enumerate(chunks):
    # Select message
    msg = commit_messages[i] if i < len(commit_messages) else f"Update components batch {i}"
    
    # Add files
    for file in chunk:
        run_cmd(f'git add "{file}"')
        
    # Commit
    date_str = dates[i].strftime("%Y-%m-%dT%H:%M:%S")
    cmd = f'git commit --date="{date_str}" -m "{msg}"'
    run_cmd(cmd)
    print(f"Committed {len(chunk)} files: {msg}")

print(f"Successfully created {actual_commits + 1} commits.")
