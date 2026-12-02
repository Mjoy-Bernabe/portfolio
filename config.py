class Config:
    OWNER = "Maryjoy"
    FULL_NAME = "Maryjoy C. Bernabe"
    PHONE = "09162802140"
    EMAIL = "maryjoybernabe687@gmail.com"
    STATEMENT = ("I am a 4th-year Computer Science student at Pamantasan ng Lungsod ng Pasig, currently "
                 "enhancing my knowledge in software development, application development, and database "
                 "management. I am passionate about building practical solutions and continuously learning "
                 "new technologies to grow as a future CS professional.")
    EDUCATION = [{"school": "Pamantasan ng Lungsod ng Pasig",
                  "degree": "Bachelor of Science in Computer Science",
                  "years": "S.Y. 2023 – Present"}]
    TITLE = "Computer Science Student / Aspiring Web Developer"
    TAGLINE = "I build practical, clean web experiences that people enjoy using."
    LOCATION = "Pasig City, Philippines"
    RESUME = "Maryjoy_Bernabe_Resume.pdf"   # <-- put your PDF in static/ with this name
    AVAILABLE = "Open for internships"       # text on the round badge (keep it short)

    INTERESTS = ("Web and application development, databases, and how good design and clean code "
                 "come together to make software people actually enjoy using.")
    GOALS = ("To grow into a full-stack developer who ships reliable, well-designed products "
             "and keeps learning with every project.")
    # "How I work" steps shown in the About section
    PROCESS = [
        {"title": "Understand", "text": "I start by learning the problem, the users, and the constraints."},
        {"title": "Design", "text": "I sketch layouts and data models before writing code."},
        {"title": "Build", "text": "I write clean, readable code and connect front end to back end."},
        {"title": "Test", "text": "I test, debug, and refine until it is dependable."},
    ]
    STRENGTHS = ["Detail-oriented", "Quick learner", "Team player", "Problem solver"]

    CERTIFICATIONS = [
        {"title": "Certificate of Appreciation — Automated Resume Screening & Interview Question Generation System",
         "issuer": "H2 Software Consulting Services Inc.", "date": "", "url": "",
         "details": "Awarded in recognition of dedication and successful completion of the thesis project using Natural Language Processing and Information Extraction, in partnership with H2 Software Consulting Services.", "topics": []},
        {"title": "SHE++ Workshop on Strategic Foresight and Introduction to Technopreneurship",
         "issuer": "SHE++ · Pamantasan ng Lungsod ng Pasig", "date": "June 4, 2025", "url": "",
         "details": "Certificate of Completion for active participation in the workshop, held at Pamantasan ng Lungsod ng Pasig, Pasig City, Metro Manila.", "topics": []},
        {"title": "Empowerment Program for Women in Tech", "issuer": "SHE++", "date": "June 3, 2025", "url": "",
         "topics": ["Workshop on Design Thinking"]},
        {"title": "Alibaba Cloud Certification", "issuer": "Alibaba Cloud Academy", "date": "July 7, 2025", "url": "",
         "topics": ["Deploying MySQL on ECS", "Introduction to Alibaba Cloud Security Services"]},
    ]
    ACHIEVEMENTS = []   # e.g. ["Dean's Lister, 2024", "Capstone project with H2 Software"]

    GITHUB_USERNAME = "Mjoy-Bernabe"     # <-- change to your GitHub username
    # Links shown in the footer
    LINKS = [
        {"name": "LinkedIn", "url": "https://www.linkedin.com/in/maryjoy-bernabe-3b614641a/"},
        {"name": "Facebook", "url": "https://www.facebook.com/maryjoy.bernabe.562"},
        {"name": "JobStreet", "url": "https://ph.jobstreet.com/profile/me"},
    ]
    PROFILE_IMAGE = "images/image.png" # put your photo in static/images and change this

    ROLES = ["Computer Science student", "Frontend & backend developer", "Software builder"]

    # logo = devicon icon path (https://devicon.dev). Leave out for a letter badge.
    SKILLS = [
        {"group": "Programming", "icon": "code", "blurb": "Languages I write in.", "items": [
            {"name": "Python", "logo": "python/python-original"},
            {"name": "JavaScript", "logo": "javascript/javascript-original"},
            {"name": "PHP", "logo": "php/php-original"},
            {"name": "Java", "logo": "java/java-original"},
            {"name": "C++", "logo": "cplusplus/cplusplus-original"},
        ]},
        {"group": "Frontend", "icon": "layout", "blurb": "Responsive, clean interfaces.", "items": [
            {"name": "HTML", "logo": "html5/html5-original"},
            {"name": "CSS", "logo": "css3/css3-original"},
            {"name": "Bootstrap", "logo": "bootstrap/bootstrap-original"},
            {"name": "React", "logo": "react/react-original"},
            {"name": "Next.js", "logo": "nextjs/nextjs-original"},
        ]},
        {"group": "Backend", "icon": "server", "blurb": "APIs and server logic.", "items": [
            {"name": "FastAPI", "logo": "fastapi/fastapi-original"},
            {"name": "Laravel", "logo": "laravel/laravel-original"},
            {"name": "Node.js", "logo": "nodejs/nodejs-original"},
            {"name": "Flask", "logo": "flask/flask-original"},
        ]},
        {"group": "Database", "icon": "db", "blurb": "Storing and querying data.", "items": [
            {"name": "MySQL", "logo": "mysql/mysql-original"},
            {"name": "MariaDB", "logo": "mariadb/mariadb-original"},
            {"name": "PostgreSQL", "logo": "postgresql/postgresql-original"},
        ]},
        {"group": "Tools", "icon": "tool", "blurb": "My everyday toolkit.", "items": [
            {"name": "GitHub", "logo": "github/github-original"},
            {"name": "VS Code", "logo": "vscode/vscode-original"},
            {"name": "Postman", "logo": "postman/postman-original"},
            {"name": "Android Studio", "logo": "androidstudio/androidstudio-original"},
            {"name": "Visual Studio", "logo": "visualstudio/visualstudio-plain"},
        ]},
        {"group": "Creative", "icon": "pen", "blurb": "Design and 3D on the side.", "items": [
            {"name": "Blender", "logo": "blender/blender-original"},
            {"name": "Photoshop", "logo": "photoshop/photoshop-plain"},
            {"name": "Illustrator", "logo": "illustrator/illustrator-plain"},
        ]},
    ]

    # Newest first. Add "repo": "https://github.com/you/repo" to link a project to its repository.
    PROJECTS = [
        {"date": "October 2026", "file": "h2.png", "image": "images/h2.png",
         "title": "Resume Screening & Interview Question Generator",
         "text": "Frontend Developer and Quality Assurance at H2 Software Consulting Service Inc. Built responsive interfaces with Next.js and TypeScript, connected them to FastAPI backend services through REST APIs, and carried out functional testing, debugging, and troubleshooting to improve reliability. The system automates resume screening and generates interview questions using Natural Language Processing and Information Extraction.",
         "tags": ["Next.js", "TypeScript", "FastAPI", "REST APIs", "NLP", "Quality Assurance"]},
        {"date": "May 2026", "file": "smart.png", "image": "images/smart.png",
         "title": "Smart Entrance, Exit & Attendance Monitoring",
         "text": "Software Developer on an integrated entrance, exit, and attendance monitoring system at Pamantasan ng Lungsod ng Pasig. Developed monitoring features, assisted with data management and analytics for institutional decision support, and tested and debugged system functionality.",
         "tags": ["Software Development", "Attendance Monitoring", "Data Management", "Analytics"]},
        {"date": "May 2026", "file": "salon.png", "image": "images/salon.png",
         "title": "Salon TwentyTwo Management & Appointments",
         "text": "A web-based salon management and appointment system for Salon TwentyTwo.",
         "tags": ["Web-Based", "Appointments"]},
        {"date": "May 2025", "file": "h2.png", "image": "images/h2.png",
         "title": "Job Interview Simulation Platform",
         "text": "Job interview platform simulation using an Artificial Neural Network and the Classification and Regression Tree (CART) algorithm.",
         "tags": ["Neural Network", "CART"]},
        {"date": "December 6, 2025", "file": "amarelle.png", "image": "images/amarelle.png",
         "title": "Amarelle",
         "text": "An academic web development project: an online fashion shop with responsive, user-friendly interfaces built using HTML and CSS. Amarelle recommends outfit colors based on skin tone, supports clothing purchases, and uses the camera to estimate body shape and measurements for a more personalized fit.",
         "tags": ["HTML", "CSS", "Responsive Design", "Fashion E-commerce"]},
    ]
