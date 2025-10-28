import streamlit as st
from PIL import Image
from scholarly import scholarly
import base64
from email.mime.text import MIMEText
import smtplib

st.set_page_config(page_title='Deepak', page_icon='🧬', layout='wide')


# ----------------- Helper utilities -----------------

def local_css(css):
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

@st.cache_data(ttl=86400)
def fetch_scholar_data(scholar_id):
    author = scholarly.search_author_id(scholar_id)
    author = scholarly.fill(author, sections=["indices", "publications"])
    return (
        author.get("citedby", 0),
        author.get("hindex", 0),
        author.get("i10index", 0),
        len(author.get("publications", [])),
    )

# ----------------- Custom CSS -----------------
css = """
.section-title{font-weight:500; font-size:8px; margin:0 0 8px 0}
.small {font-size:4px; color: #6c6c6c}
.card { padding:12px; border-radius:12px; box-shadow:0 2px 6px rgba(0,0,0,0.08); background-color: #001F3; margin-top: 10px; }
.project-title {font-weight:500; font-size:4px}

#navbar {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    background-color: red;
    z-index: 9999;
    padding: 10px 20px;
    box-shadow: 0 2px 5px rgba(0,0,0,0.1);
}

/* Add top padding to page so content isn't hidden under navbar */
body > div:first-child {
    padding-top: 60px;
}
"""
local_css(css)


# --- SESSION FOR ACTIVE PAGE ---
if "active_page" not in st.session_state:
    st.session_state.active_page = "About"
if "show_profile" not in st.session_state:
    st.session_state.show_profile = False

# ----------------- TOP NAVBAR -----------------
def top_navbar():
    # Start container for navbar
    st.markdown('<div id="navbar">', unsafe_allow_html=True)

    cols = st.columns([1,1,1,1,4,2])

    if cols[0].button("About"):
        st.session_state.active_page = "About"
    if cols[1].button("Blogs"):
        st.session_state.active_page = "Blogs"
    if cols[2].button("Publications"):
        st.session_state.active_page = "Publications"
    if cols[3].button("Contact"):
        st.session_state.active_page = "Contact"

    with cols[5]:
        st.markdown(
        """
        <div style="display: flex; gap: 10px;">
            <a href="https://www.linkedin.com/in/deepak-jena-0b8563159/" target="_blank">
                <img src="https://cdn-icons-png.flaticon.com/512/174/174857.png" width="25">
            </a>
            <a href="https://github.com/deepakjena922" target="_blank">
                <img src="https://github.githubassets.com/images/modules/logos_page/GitHub-Mark.png" width="25">
            </a>
            <a href="https://www.researchgate.net/profile/Deepak-Jena-5?ev=hdr_xprf" target="_blank">
            <img src="https://upload.wikimedia.org/wikipedia/commons/5/5e/ResearchGate_icon_SVG.svg" width="25">
    </a>
        </div>
        """,
        unsafe_allow_html=True
    )
    # Close container div
    st.markdown('</div>', unsafe_allow_html=True)

        

# ----------------- SIDEBAR -----------------
def render_sidebar():
    st.sidebar.markdown(
        """
        <style>
        [data-testid="stSidebar"] {
            width: 330px;
            min-width: 330px;
            max-width: 330px;
        }
        </style>
        """, unsafe_allow_html=True
    )
  
    st.sidebar.image('data/DSC_9018.JPG', width=290)
    #st.sidebar.write("📩 deepakjenabinf@gmail.com",)
    #st.sidebar.write("📞 +91 8328812149")

  
#     with open("data/DeepakJenaResume.pdf", "rb") as f:
#         cv_data = f.read()

# # Sidebar section
#     st.sidebar.title("Resume")

#     # CV download button in sidebar
#     st.sidebar.download_button(
#         label="👉 Click here",
#         data=cv_data,
#         file_name="DeepakJenaResume.pdf",
#         mime="application/pdf"
#     )
    

# ----------------- ABOUT PAGE -----------------
def render_about():
    with st.container():
        col1, col2 = st.columns([3, 1], gap='large')
        with col1:
            st.markdown(
                """
                <style>
                .typing-container {
                    font-family: 'JetBrains Mono', monospace;
                    font-size: 42px;
                    font-weight: 700;
                    white-space: nowrap;
                    overflow: hidden;
                    border-right: 3px solid #00FF9F;
                    width: 0;
                    animation: typing 2s steps(20, end) forwards, blink 0.75s step-end infinite;
                }
                @keyframes typing { from { width: 0 } to { width: 340px } }
                @keyframes blink { from { border-color: transparent } to { border-color: #00FF9F } }
                </style>
                <div class="typing-container"><span style="color:#00E0FF;">Deepak</span> <span style="color:#00FF9F;">Jena</span></div>
                """,
                unsafe_allow_html=True
            )

            st.markdown('PhD scholar at [Kalinga Institute of Industrial Technology (KIIT)](https://biotech.kiit.ac.in/)')
            st.markdown('Chief Scientific Officer at [Omixir Bioinformatics](https://omixir.com/)')
            st.write("""
            I am a bioinformatician with a passion for exploring genomics, immunogenomics, and systems biology — blending wet-lab knowledge 
            with computational analysis to build reproducible pipelines and impactful projects.
            """)
            st.write("""
            I specialize in analyzing multi-omics data, developing computational models, and integrating large-scale datasets to generate meaningful biological insights.
            """)
            st.write("""
            Apart from research, I actively contribute to open science initiatives, sharing reproducible workflows and mentoring computational biology communities.
            """)

        with col2:
            st.markdown(" ")
            st.markdown('<h3><a href="https://scholar.google.com/citations?hl=en&user=bYIFV-sAAAAJ" target="_blank" style="text-decoration:none; color:white;">📊 Google Scholar Stats</a></h3>', unsafe_allow_html=True)
            citations, h_index, i10_index, total_papers = fetch_scholar_data("bYIFV-sAAAAJ")
            c1, c2 = st.columns(2)
            c1.metric("📚 Total Papers", total_papers)
            c2.metric("📈 Citations", citations)
            c3, c4 = st.columns(2)
            c3.metric("🏅 h-index", h_index)
            c4.metric("🔢 i10-index", i10_index)

    # INTERESTS & EDUCATION
    with st.container():
        st.markdown('---')
        left, right = st.columns([1,2],gap='small')
        with left:
            st.header('Interests')
            st.write("""
- Pharmacogenomics
- Clinical Genomics
- Population Genomics
- Gene Regulation
- Immunogenomics
- Machine Learning
            """)
        with right:
            st.header('Education')
            st.write("🎓 MSc in Bioinformatics, Pondicherry University, Puducherry, 2019.")
            st.write("🎓 Bachelor of Sciences (Bioinformatics), Utkal University, 2017.")


# ----------- news --------------
    with st.container():
        st.markdown('---')
        st.header('news')

        news_items = [
            ("Dec 6, 2024", "Attended The 9th Annual Conference of **Indian Academy of Medical Genetics (IAMG)**, 2024"),
            ("Sep 12, 2024", "Started PhD at the Kalinga Institute of Industrial Technology (KIIT), Bhubaneswar"),
            ("Oct 1, 2023", "Joined as Project Associate-II at Institute of Life Sciences, Bhubaneswar")
        ]

        for date, desc in news_items:
            col1, col2 = st.columns([1, 5])  # adjust ratio as needed
            col1.markdown(f"**{date}**")
            col2.markdown(desc)

# ----------- latest posts --------------
    with st.container():
        st.markdown('---')
        st.subheader('latest posts')

# ----------------- BLOGS PAGE -----------------
def render_blogs():
    st.subheader("Blogs Section (Coming Soon)")


# ----------------- CONTACT PAGE -----------------
def render_contact():
    with st.container():
        st.markdown('---')
        st.header('Contact')
        contact_col, info_col = st.columns([2, 1])

        with contact_col:
            with st.form('contact_form'):
                name = st.text_input('Your name')
                email = st.text_input('Your email')
                message = st.text_area('Message')
                submit = st.form_submit_button('Send')

                if submit:
                    if name and email and message:
                        send_email(name, email, message)
                        st.success("✅ Message sent successfully!")
                    else:
                        st.error("Please fill all fields before submitting.")


# ----------------- EMAIL FUNCTION -----------------
def send_email(name, sender_email, message):
    receiver_email = "deepakjenabinf@gmail.com"  # Your receiving email
    subject = f"New message from {name}"
    body = f"From: {name} <{sender_email}>\n\n{message}"

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver_email

    smtp_server = "smtp.gmail.com"
    smtp_port = 587
    smtp_user = "deepakjenabinf@gmail.com"
    smtp_password = "rrqk kajz aezn beci"  # Use Gmail App Password

    with smtplib.SMTP(smtp_server, smtp_port) as server:
        server.starttls()
        server.login(smtp_user, smtp_password)
        server.sendmail(sender_email, receiver_email, msg.as_string())



# ----------------- MAIN APP -----------------
top_navbar()
st.markdown("---")
render_sidebar()

if st.session_state.active_page == "About":
    render_about()
elif st.session_state.active_page == "Blogs":
    render_blogs()
elif st.session_state.active_page == "Publications":
    st.subheader("Publications Section (Coming Soon)")
elif st.session_state.active_page == "Contact":
    render_contact()

# ----------------- Footer -----------------
st.markdown('---')
#colf1, colf2 = st.columns([2, 2])
#with colf1:
st.write('© Copyright 2025 Deepak Jena. Last updated: September 10, 2025.')
#with colf2:
#    st.write('Built by Deepak with ❤️')