import streamlit as st

st.set_page_config(
    page_title="AI Learning Resource & Roadmap Recommender",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI Learning Resource & Roadmap Recommender System")
st.markdown("""
### 🎓 Smart Study Assistant for CSVTU Students

This platform helps students find the **best YouTube learning videos**, **study roadmap**, and **recommended learning resources** based on their branch, semester, and subject.

🚀 Learn Faster | 📚 Study Smarter | 🎯 Score Better
""")

st.write("Enter a topic and get a learning roadmap with YouTube resources.")
university = st.selectbox(
    "Select University",
    ["CSVTU"]
)

branch = st.selectbox(
    "Select Branch",
    ["CSE", "CSE (AI)", "IT", "Civil", "Mechanical", "Electrical"]
)

semester = st.selectbox(
    "Select Semester",
    ["1st", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th"]
)
subject = st.selectbox(
    "Select Subject",
    [
        # 1st Semester
        "Engineering Mathematics-I",
        "Engineering Physics",
        "Engineering Chemistry",
        "Basic Electrical Engineering",
        "Programming for Problem Solving",

        # 2nd Semester
        "Engineering Mathematics-II",
        "Basic Electronics Engineering",
        "Engineering Graphics",
        "Environmental Science",
        "Communication Skills",

        # 3rd Semester
        "Mathematics-III",
        "Data Structure",
        "Digital Electronics",
        "Object Oriented Programming",
        "Discrete Mathematics",

        # 4th Semester
        "Mathematics-IV",
        "Database Management System",
        "Operating System",
        "Python Programming",
        "Design and Analysis of Algorithms",
        "Computer Organization",
        "Software Engineering",

        # 5th Semester
        "Computer Networks",
        "Theory of Computation",
        "Machine Learning",
        "Web Technology",
        "Compiler Design",
        "Cyber Security",

        # 6th Semester
        "Artificial Intelligence",
        "Cloud Computing",
        "Data Mining",
        "Internet of Things",
        "Software Testing",
        "Mobile Computing",

        # 7th Semester
        "Deep Learning",
        "Natural Language Processing",
        "Big Data Analytics",
        "Blockchain",
        "Major Project Phase-I",

        # 8th Semester
        "Major Project",
        "Internship",
        "Seminar",
        "Comprehensive Viva"
    ]
)
st.subheader("✨ Features")

st.markdown("""
✅ Personalized Learning Roadmap

✅ Best YouTube Video Recommendations

✅ Semester-wise Subject Selection

✅ CSVTU Based Learning

✅ Beginner to Advanced Guidance

✅ Daily Practice Suggestions
""")

topic = st.text_input("Enter a Topic")

level = st.selectbox(
    "Select Difficulty Level",
    ["Beginner", "Intermediate", "Advanced"]
)

if st.button("Generate Roadmap"):
   st.success(f"Topic: {topic}")
   st.info(f"Level: {level}")
   st.subheader("📅 30-Day Learning Roadmap")

st.markdown("""
### ✅ Week 1 : Build Strong Fundamentals
• Learn basic concepts of the subject.
• Watch beginner-friendly YouTube videos.
• Make short notes.

### ✅ Week 2 : Practice & Understand
• Practice important questions.
• Revise concepts.
• Watch PYQ explanation videos.

### ✅ Week 3 : Apply Your Knowledge
• Solve Previous Year Questions (PYQs).
• Practice coding or numerical problems.
• Take short quizzes.

### ✅ Week 4 : Final Revision
• Revise all topics.
• Solve mock tests.
• Watch quick revision videos.
• Prepare confidently for the exam.
""")
search = topic.replace(" ", "+")

st.subheader("🎥 Recommended YouTube Learning")

st.markdown(f"[▶ Learn {topic} - FreeCodeCamp](https://www.youtube.com/results?search_query={search}+FreeCodeCamp)")
st.markdown(f"[▶ {topic} Tutorial - Apna College](https://www.youtube.com/results?search_query={search}+Apna+College)")
st.markdown(f"[▶ {topic} Course - CodeWithHarry](https://www.youtube.com/results?search_query={search}+CodeWithHarry)")
st.markdown(f"[▶ {topic} Playlist](https://www.youtube.com/results?search_query={search}+Playlist)")

st.subheader("📘 Suggested Practice")

st.write("• Read documentation")
st.write("• Watch 2–3 videos daily")
st.write("• Practice coding every day")
st.write("• Build one mini project")
st.markdown("---")

st.success("🎉 Happy Learning! Best of Luck for Your Exams.")

st.markdown("""
## 🌟 Thank You for Using Our Website

We hope this platform helps CSVTU students discover the best learning resources, YouTube lectures, and personalized roadmaps to achieve academic success.

📚 Learn Smart • 🎯 Practice PYQs • 🚀 Achieve Your Goals
""")

st.markdown("### 💻 Developed By")
st.markdown("**🚀 AI Learning Resource & Roadmap**")
st.caption("© 2026 AI Learning Resource & Roadmap Recommender System | Made with Python & Streamlit")