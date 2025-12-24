import streamlit as st

st.set_page_config(page_title="Career Pathfinder Quiz", layout="centered")
st.text("Welcome to the Career Pathfinder Quiz! "
        "Today, we will find the top three career option for you after this short survey. Press start to begin.")
# Session state setup
if "step" not in st.session_state:
    st.session_state.step = 0
    st.session_state.started = False
    st.session_state.scores = {
        "analytical": 0,
        "creative": 0,
        "social": 0,
        "practical": 0,
        "entrepreneurial": 0,
        "athlete": 0
    }
if st.button("Start") == True:
    st.session_state.started = True
# st.button("Start", key="quiz_started")
if st.session_state.started == True:
    questions = [
        {"question": "Do you enjoy solving puzzles or math problems?", "weights": {"analytical": 2}},
        {"question": "Do you enjoy sports, physical games, working out, or any of that kind?", "weights": {"athlete": 2}},
        {"question": "Do you enjoy writing stories, drawing, or designing?", "weights": {"creative": 2}},
        {"question": "Do you like helping others and talking to people?", "weights": {"social": 2}},
        {"question": "Do you enjoy working with tools or fixing things?", "weights": {"practical": 2}},
        {"question": "Do you dream of starting your own business?", "weights": {"entrepreneurial": 2}},
        {"question": "Are you curious about how the world works (e.g., science or research)?", "weights": {"analytical": 1}},
        {"question": "Do you enjoy expressing yourself through music, art, or writing?", "weights": {"creative": 1}},
        {"question": "Do you like teaching, coaching, or mentoring others?", "weights": {"social": 1}},
        {"question": "Do you watch a lot of sports on television?", "weights": {"athlete": 1}},
        {"question": "Are you interested in machines, electronics, or how things are built?", "weights": {"practical": 1}},
        {"question": "Do you like taking risks and making bold decisions?", "weights": {"entrepreneurial": 1}},
    ]

    career_options = {
        "analytical": ["Software Developer", "Data Scientist", "Engineer", "Research Scientist"],
        "creative": ["Graphic Designer", "Writer", "Filmmaker", "UI/UX Designer"],
        "social": ["Psychologist", "Teacher", "Social Worker", "Counselor"],
        "practical": ["Mechanical Engineer", "Electrician", "Technician", "Carpenter"],
        "entrepreneurial": ["Entrepreneur", "Business Manager", "Startup Founder", "Marketing Specialist"],
        "athlete": ["Professional Athlete", "Olympian", "Bodybuilder", "Fitness Instructor"]
    }

    st.title("🎯 Career Pathfinder Quiz")

    # Display question
    if st.session_state.step < len(questions):
        q = questions[st.session_state.step]
        st.subheader(f"Question {st.session_state.step + 1} of {len(questions)}")
        st.write(q["question"])
        col1, col2 = st.columns(2)
        if col1.button("Yes", key=f"yes_{st.session_state.step}"):
            for cat in q["weights"]:
                st.session_state.scores[cat] += q["weights"][cat]
            st.session_state.step += 1
            st.rerun()
        elif col2.button("No", key=f"no_{st.session_state.step}"):
            pass
            st.session_state.step += 1
            st.rerun()

    # Results
    else:
        st.success("✅ All questions answered! Here's what we found:\n")

        a = st.session_state.scores["analytical"]
        c = st.session_state.scores["creative"]
        p = st.session_state.scores["practical"]
        s = st.session_state.scores["social"]
        e = st.session_state.scores["entrepreneurial"]
        t = st.session_state.scores["athlete"]
        scores = [a, c, p, s, e, t]
        best = max(scores)
        confidence = 6
        for i in range(len(scores)):
            if scores[i] == best:
                confidence -= 1
      #  for index, item in enumerate(scores):
      #       for n in range(1, 7):
      #          try:
      #              if scores[index] == scores[n]:
      #                  confidence -= 1
      #                  print(confidence)
      #          except IndexError:
      #              break

        sorted_scores = sorted(st.session_state.scores.items(), key=lambda x: x[1], reverse=True)

        for cat, score in sorted_scores[:3]:
            st.subheader(f"Top Interest Area: {cat.capitalize()} ({score} points)")
            for career in career_options[cat]:
                st.markdown(f"- {career}")
            st.write("")

        st.markdown("---")
        st.info("🎓 These are just suggestions! Follow your curiosity, try new things, and enjoy the journey.")

        if st.button("🔁 Retake Quiz"):
            st.session_state.step = 0
            for k in st.session_state.scores:
                st.session_state.scores[k] = 0
        st.subheader(f"Confidence Level: {confidence + 1}/6")