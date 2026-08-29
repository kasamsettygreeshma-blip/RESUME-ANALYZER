from tkinter import *
from tkinter import messagebox
import webbrowser

# ---------------- WINDOW ----------------
root = Tk()
root.title("Smart Resume Analyzer with Google Search")
root.geometry("850x750")
root.configure(bg="#EAF7FF")

Label(root,
      text="SMART RESUME ANALYZER",
      bg="#0077B6",
      fg="white",
      font=("Arial",20,"bold"),
      pady=10).pack(fill=X)

# ---------------- VARIABLES ----------------
name = StringVar()
education = StringVar()
skills = StringVar()
interest = StringVar()

recommended_career = ""

# ---------------- INPUT FORM ----------------
frame = Frame(root,bg="#EAF7FF")
frame.pack(pady=15)

Label(frame,text="Name",bg="#EAF7FF",font=("Arial",11,"bold")).grid(row=0,column=0,padx=10,pady=5,sticky=W)
Entry(frame,textvariable=name,width=40).grid(row=0,column=1,pady=5)

Label(frame,text="Education",bg="#EAF7FF",font=("Arial",11,"bold")).grid(row=1,column=0,padx=10,pady=5,sticky=W)
Entry(frame,textvariable=education,width=40).grid(row=1,column=1,pady=5)

Label(frame,text="Skills (comma separated)",bg="#EAF7FF",font=("Arial",11,"bold")).grid(row=2,column=0,padx=10,pady=5,sticky=W)
Entry(frame,textvariable=skills,width=40).grid(row=2,column=1,pady=5)

Label(frame,text="Interest",bg="#EAF7FF",font=("Arial",11,"bold")).grid(row=3,column=0,padx=10,pady=5,sticky=W)
Entry(frame,textvariable=interest,width=40).grid(row=3,column=1,pady=5)

# ---------------- OUTPUT BOX ----------------
output = Text(root,height=18,width=95,font=("Arial",10))
output.pack(pady=15)

# ---------------- CAREER DATABASE ----------------
career_data = [
    ("AI Engineer",
     ["python","machine learning","ai"],
     "₹8 - ₹20 LPA",
     ["TensorFlow","Deep Learning","Python Certification"]),

    ("Data Scientist",
     ["python","sql","statistics"],
     "₹7 - ₹18 LPA",
     ["Pandas","Power BI","Machine Learning"]),

    ("Machine Learning Engineer",
     ["python","ai","machine learning","sql"],
     "₹9 - ₹22 LPA",
     ["TensorFlow","Scikit-learn","Deep Learning"]),

    ("Python Full Stack Developer",
     ["python","html","css","javascript"],
     "₹5 - ₹15 LPA",
     ["Flask","Django","Bootstrap"]),

    ("Java Full Stack Developer",
     ["java","html","css","javascript"],
     "₹5 - ₹16 LPA",
     ["Spring Boot","React","MySQL"]),

    ("Frontend Developer",
     ["html","css","javascript"],
     "₹4 - ₹10 LPA",
     ["React","Bootstrap","Figma"]),

    ("Backend Developer",
     ["python","sql","api"],
     "₹6 - ₹15 LPA",
     ["Flask","Django","REST API"]),

    ("Software Engineer",
     ["java","sql"],
     "₹4 - ₹12 LPA",
     ["Spring Boot","Git","DSA"]),

    ("Cyber Security Analyst",
     ["networking","cybersecurity","linux"],
     "₹6 - ₹18 LPA",
     ["CEH","Cisco CyberOps","Security+"]),

    ("Ethical Hacker",
     ["python","cybersecurity","linux"],
     "₹8 - ₹20 LPA",
     ["CEH","Kali Linux","Penetration Testing"]),

    ("Cloud Engineer",
     ["aws","azure","cloud","python"],
     "₹7 - ₹20 LPA",
     ["AWS Cloud Practitioner","Docker","Kubernetes"]),

    ("DevOps Engineer",
     ["linux","docker","aws"],
     "₹8 - ₹22 LPA",
     ["Jenkins","Terraform","Kubernetes"]),

    ("Database Administrator",
     ["sql","oracle","database"],
     "₹5 - ₹14 LPA",
     ["Oracle SQL","MongoDB","MySQL"]),

    ("Android Developer",
     ["java","android"],
     "₹5 - ₹12 LPA",
     ["Kotlin","Firebase"]),

    ("UI/UX Designer",
     ["figma","design","photoshop"],
     "₹4 - ₹10 LPA",
     ["Adobe XD","Figma"]),

    ("Network Engineer",
     ["networking","ccna"],
     "₹4 - ₹11 LPA",
     ["CCNA","Routing","Switching"])
]

# ---------------- ANALYZE FUNCTION ----------------
def analyze_resume():
    global recommended_career

    output.delete(1.0,END)

    user_skills = [i.strip().lower() for i in skills.get().split(",")]

    output.insert(END,"SMART RESUME ANALYSIS REPORT\n")
    output.insert(END,"="*65+"\n\n")

    output.insert(END,f"Name : {name.get()}\n")
    output.insert(END,f"Education : {education.get()}\n")
    output.insert(END,f"Interest : {interest.get()}\n\n")

    found = False

    for career, required, salary, courses in career_data:

        matched = list(set(required) & set(user_skills))

        if len(matched) >= 2:

            if not found:
                recommended_career = career

            found = True

            missing = list(set(required)-set(user_skills))
            score = int((len(matched)/len(required))*100)

            output.insert(END,f"Career : {career}\n")
            output.insert(END,f"Match Score : {score}%\n")
            output.insert(END,f"Estimated Salary : {salary}\n")

            output.insert(END,"Matched Skills : ")
            output.insert(END,", ".join(matched)+"\n")

            if missing:
                output.insert(END,"Missing Skills : ")
                output.insert(END,", ".join(missing)+"\n")

            output.insert(END,"Recommended Certifications : ")
            output.insert(END,", ".join(courses)+"\n")

            output.insert(END,"-"*65+"\n")

    if not found:
        recommended_career = "Software Developer"

        output.insert(END,"No strong career match found.\n\n")
        output.insert(END,"Suggested Career : Software Developer\n")
        output.insert(END,"Learn Python, SQL, HTML, CSS, JavaScript, Git and Cloud Computing.\n")

# ---------------- GOOGLE SEARCH FUNCTIONS ----------------
def google_jobs():
    if recommended_career:
        webbrowser.open(
            f"https://www.google.com/search?q={recommended_career}+jobs+in+India"
        )
    else:
        messagebox.showwarning("Warning","Analyze resume first.")

def google_courses():
    if recommended_career:
        webbrowser.open(
            f"https://www.google.com/search?q={recommended_career}+courses+certification"
        )
    else:
        messagebox.showwarning("Warning","Analyze resume first.")

def google_salary():
    if recommended_career:
        webbrowser.open(
            f"https://www.google.com/search?q={recommended_career}+salary+in+India"
        )
    else:
        messagebox.showwarning("Warning","Analyze resume first.")

# ---------------- BUTTONS ----------------
Button(root,
       text="Analyze Resume",
       command=analyze_resume,
       bg="green",
       fg="white",
       font=("Arial",12,"bold"),
       width=25).pack(pady=5)

Button(root,
       text="Google Jobs",
       command=google_jobs,
       bg="#4285F4",
       fg="white",
       font=("Arial",11,"bold"),
       width=25).pack(pady=5)

Button(root,
       text="Google Courses",
       command=google_courses,
       bg="#34A853",
       fg="white",
       font=("Arial",11,"bold"),
       width=25).pack(pady=5)

Button(root,
       text="Google Salary",
       command=google_salary,
       bg="#FBBC05",
       fg="black",
       font=("Arial",11,"bold"),
       width=25).pack(pady=5)

root.mainloop()