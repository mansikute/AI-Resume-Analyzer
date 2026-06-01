import streamlit as st
from pypdf import PdfReader

st.set_page_config(page_title="AI Career Recommendation System")

st.title("AI Career Recommendation System")
st.write("Upload your Resume and get Career Guidance")

career_data = {
    "BCA": {
        "jobs": ["Python Developer", "Web Developer"],
        "skills": ["Python", "SQL", "Git", "Django"]
    },
    "MCA": {
        "jobs": ["Software Engineer", "Backend Developer"],
        "skills": ["Python", "SQL", "Git"]
    },
    "B.Tech": {
        "jobs": ["Software Engineer", "Data Analyst"],
        "skills": ["Python", "SQL", "Power BI", "Git"]
    },
    "BE": {
        "jobs": ["Software Engineer", "Data Analyst"],
        "skills": ["Python", "SQL", "Power BI", "Git"]
    },
    "B.Com": {
        "jobs": ["Accountant", "Banking Associate"],
        "skills": ["Accounting", "Excel", "Tally", "GST"]
    },
    "MBA": {
        "jobs": ["Business Analyst", "Marketing Executive"],
        "skills": ["Marketing", "Communication", "Excel", "Power BI"]
    },
    "BBA": {
        "jobs": ["HR Executive", "Sales Executive"],
        "skills": ["Recruitment", "Communication", "Sales", "Excel"]
    }
}

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

if uploaded_file is not None:

    reader = PdfReader(uploaded_file)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    st.success("Resume Uploaded Successfully!")

    st.subheader("Education Detected")

    degrees = [
        "BCA", "MCA", "B.Tech", "BE",
        "B.Com", "MBA", "BBA"
    ]

    found_degrees = []

    for degree in degrees:
        if degree.lower() in text.lower():
            found_degrees.append(degree)

    if found_degrees:
        for degree in found_degrees:
            st.success(degree)
    else:
        st.warning("No Degree Detected")

    st.subheader("Skills Found")

    all_skills = [
        "Python", "Java", "C", "C++",
        "SQL", "HTML", "CSS",
        "JavaScript", "React",
        "Django", "Git",
        "Excel", "Accounting",
        "Finance", "Tally",
        "GST", "Marketing",
        "Communication",
        "Recruitment",
        "Sales", "Power BI"
    ]

    found_skills = []

    for skill in all_skills:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    if found_skills:
        for skill in found_skills:
            st.success(skill)

    st.subheader("Recommended Careers")

    required_skills = []

    for degree in found_degrees:

        if degree in career_data:

            for job in career_data[degree]["jobs"]:
                st.success(job)

            required_skills.extend(
                career_data[degree]["skills"]
            )

    required_skills = list(set(required_skills))

    st.subheader("Missing Skills")

    missing_skills = []

    for skill in required_skills:

        if skill not in found_skills:
            missing_skills.append(skill)

    if missing_skills:
        for skill in missing_skills:
            st.error(skill)
    else:
        st.success("All Required Skills Available")

    st.subheader("Career Match Percentage")

    if len(required_skills) > 0:

        match_score = int(
            ((len(required_skills) - len(missing_skills))
            / len(required_skills)) * 100
        )

        st.progress(match_score)
        st.write(f"Match Score: {match_score}%")

    st.subheader("Resume Score")

    score = min(len(found_skills) * 10, 100)

    st.progress(score)
    st.write(f"Resume Score: {score}/100")

    st.subheader("Learning Roadmap")

    if missing_skills:

        for i, skill in enumerate(
            missing_skills,
            start=1
        ):
            st.write(
                f"Week {i}: Learn {skill}"
            )

    st.subheader("Interview Questions")

    if "Python" in found_skills:
        st.write("Python:")
        st.write("1. What is Python?")
        st.write("2. What is OOP?")
        st.write("3. Difference between List and Tuple?")

    if "SQL" in found_skills:
        st.write("SQL:")
        st.write("1. What is Primary Key?")
        st.write("2. What is JOIN?")
        st.write("3. Difference between WHERE and HAVING?")

    if "Java" in found_skills:
        st.write("Java:")
        st.write("1. What is JVM?")
        st.write("2. What is Inheritance?")
        st.write("3. What is Polymorphism?")

    st.subheader("Career Advice")

    if "BCA" in found_degrees:
        st.info("Focus on Python, SQL, Git and Django.")

    if "B.Com" in found_degrees:
        st.info("Learn Tally, GST and Advanced Excel.")

    if "MBA" in found_degrees:
        st.info("Learn Power BI and Business Analytics.")

    if "BBA" in found_degrees:
        st.info("Improve Communication and Recruitment skills.")