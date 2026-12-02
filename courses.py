"""Course roadmaps and study resources for each SmartTrack track.

ROADMAP_COURSES: ordered list of real courses per track (what to take, in what order).
RESOURCES: extra YouTube channels (Arabic and English), docs and practice sites.
Websites change over time, so open each link once before presenting the project.
"""
from urllib.parse import quote_plus

# ----------------------------------------------------------------- helpers
LENGTH = {
    "S": ("Short · under 10h", 8),
    "M": ("Medium · 10-40h", 25),
    "L": ("Long · 40h+", 60),
}

def yt_search(label, query):
    """A YouTube search link: always opens, and shows the best Arabic matches."""
    return (f"{label} (YouTube search)", "https://www.youtube.com/results?search_query=" + quote_plus(query))

def C(stage, title, provider, kind, level, length, url, learn, ar=None):
    return {"stage": stage, "title": title, "provider": provider, "kind": kind, "level": level,
            "length": length, "url": url, "learn": learn, "ar": ar}

def R(name, kind, lang, level, url, note):
    return {"name": name, "kind": kind, "lang": lang, "level": level, "url": url, "note": note}

# ----------------------------------------------------------------- Arabic channels
ELZERO = "https://www.youtube.com/channel/UCSNkfKl4cU-55Nm-ovsvOHQ"
ITSHARE = "https://www.youtube.com/channel/UCAnKG3oVk3__suhuv9181rw/playlists"
HASSOUNA = "https://www.youtube.com/user/HassounaAcademy/playlists"
SEMICOLON = "https://www.youtube.com/semicolonacademy/"
ACP = "https://www.youtube.com/user/nobody123497/"
FREE4ARAB = "https://www.youtube.com/user/Nourelhoda2011"
NEWBAGHDAD = "https://www.youtube.com/user/alxs1aa/"
HEGAZY = "https://www.youtube.com/user/Zigoo0/videos"
MENNA = "https://www.youtube.com/channel/UCWO6ygW6SReNF_74KGVm5IA/featured"
DS_FAMILY = "https://www.youtube.com/channel/UCrhMuVw3B1FaEb1GKl3aYZw"
AYMAN_SQL = "https://www.youtube.com/user/TheSQLPro/"
NERDS = "https://www.youtube.com/channel/UCnDAXfhnL5j-KhHc1KhvXHw/"
SIXWRNI = "https://www.youtube.com/c/6wrni"
BALFAQIH = "https://www.youtube.com/c/OBalfaqih"
SABRY = "https://www.youtube.com/channel/UCHI6zFMbLNQlQ2q1q9NodGw"
TARIQ = "https://www.youtube.com/channel/UCTli-xFwKT1tDkR8HZ3x7jA"
HOMSI = "https://www.youtube.com/user/drnour/"

# ----------------------------------------------------------------- roadmap courses
ROADMAP_COURSES = {
    "ai-ml": [
        C("Foundations", "CS50's Introduction to Programming with Python", "Harvard CS50", "Course", "Beginner", "M",
          "https://cs50.harvard.edu/python/", "Python basics, functions, files, libraries and testing.",
          ("Elzero Web School · Python course", ELZERO)),
        C("Foundations", "Kaggle Learn: Pandas", "Kaggle", "Interactive", "Beginner", "S",
          "https://www.kaggle.com/learn/pandas", "Select, filter, group and clean tables with pandas.",
          ("Data Science & Software Engineering family", DS_FAMILY)),
        C("Math", "Statistics Fundamentals", "StatQuest (Josh Starmer)", "YouTube", "Beginner", "M",
          "https://www.youtube.com/@statquest", "Distributions, correlation and p-values, explained simply."),
        C("Core ML", "Machine Learning Specialization", "Andrew Ng · DeepLearning.AI", "Course", "Beginner", "L",
          "https://www.coursera.org/specializations/machine-learning-introduction",
          "Regression, classification, decision trees and how to evaluate models.",
          ("Menna Moataz · Machine Learning", MENNA)),
        C("Practice", "Kaggle Learn: Intro to Machine Learning", "Kaggle", "Interactive", "Beginner", "S",
          "https://www.kaggle.com/learn/intro-to-machine-learning", "Build and validate your first models with scikit-learn."),
        C("Go deeper", "Practical Deep Learning for Coders", "fast.ai", "Course", "Intermediate", "L",
          "https://course.fast.ai", "Neural networks and real projects, top-down and practical."),
    ],
    "data-analysis": [
        C("Foundations", "Google Data Analytics Certificate", "Google · Coursera", "Course", "Beginner", "L",
          "https://www.coursera.org/professional-certificates/google-data-analytics",
          "The full analyst workflow: spreadsheets, SQL, R and dashboards."),
        C("SQL", "SQLBolt: Interactive SQL lessons", "SQLBolt", "Interactive", "Beginner", "S",
          "https://sqlbolt.com", "SELECT, JOIN, GROUP BY and subqueries with instant feedback.",
          ("Ayman El-Ghazali · SQL", AYMAN_SQL)),
        C("Python", "Kaggle Learn: Pandas", "Kaggle", "Interactive", "Beginner", "S",
          "https://www.kaggle.com/learn/pandas", "Clean and summarize real datasets with Python.",
          ("Data Science & Software Engineering family", DS_FAMILY)),
        C("Visualization", "Kaggle Learn: Data Visualization", "Kaggle", "Interactive", "Beginner", "S",
          "https://www.kaggle.com/learn/data-visualization", "Choose the right chart and tell a story with seaborn."),
        C("Dashboards", "Microsoft Learn: Power BI", "Microsoft", "Course", "Beginner", "M",
          "https://learn.microsoft.com/en-us/training/powerplatform/power-bi/", "Build interactive dashboards and reports."),
        C("Portfolio", "Data Analyst Bootcamp", "Alex The Analyst", "YouTube", "Beginner", "M",
          "https://www.youtube.com/@AlexTheAnalyst", "Portfolio projects with SQL, Excel and Tableau."),
    ],
    "cybersecurity": [
        C("Foundations", "Google Cybersecurity Certificate", "Google · Coursera", "Course", "Beginner", "L",
          "https://www.coursera.org/professional-certificates/google-cybersecurity",
          "Security basics, risk, Linux, SQL and incident response.",
          ("Free4arab IT · Networks & security", FREE4ARAB)),
        C("Networking", "Free CCNA course", "NetworkChuck", "YouTube", "Beginner", "L",
          "https://www.youtube.com/@NetworkChuck", "IP addressing, switching, routing and how networks really work.",
          ("Hassouna Academy · Networking", HASSOUNA)),
        C("Linux", "Linux Journey", "Linux Journey", "Interactive", "Beginner", "S",
          "https://linuxjourney.com", "Command line, permissions, processes and users.",
          yt_search("Linux course in Arabic", "كورس لينكس كامل بالعربي")),
        C("Security basics", "CompTIA Security+ training", "Professor Messer", "YouTube", "Beginner", "L",
          "https://www.youtube.com/@professormesser", "Threats, cryptography, identity, and security operations.",
          ("Ebrahim Hegazy · Information security", HEGAZY)),
        C("Hands-on", "TryHackMe learning paths", "TryHackMe", "Interactive", "Beginner", "M",
          "https://tryhackme.com", "Guided, legal labs from pre-security to junior penetration testing.",
          ("TheNewBaghdad · Security courses", NEWBAGHDAD)),
        C("Practice", "OverTheWire: Bandit", "OverTheWire", "Interactive", "Beginner", "S",
          "https://overthewire.org/wargames/bandit/", "A wargame that teaches the Linux command line through puzzles."),
    ],
    "full-stack": [
        C("Foundations", "HTML and CSS (Responsive Web Design)", "freeCodeCamp", "Interactive", "Beginner", "M",
          "https://www.freecodecamp.org/learn", "Structure and style real pages, then make them responsive.",
          ("Elzero Web School · HTML & CSS", ELZERO)),
        C("JavaScript", "The Modern JavaScript Tutorial", "javascript.info", "Docs", "Beginner", "M",
          "https://javascript.info", "From variables to async code, explained clearly.",
          ("Elzero Web School · JavaScript", ELZERO)),
        C("Tools", "GitHub Skills", "GitHub", "Interactive", "Beginner", "S",
          "https://skills.github.com", "Git, pull requests and collaboration through short guided projects.",
          yt_search("Git & GitHub in Arabic", "كورس جيت وجيت هب بالعربي")),
        C("Frontend", "Learn React", "React team", "Docs", "Intermediate", "M",
          "https://react.dev/learn", "Components, state and building real interfaces.",
          ("Semicolon Academy · Frontend", SEMICOLON)),
        C("Databases", "CS50's Introduction to Databases with SQL", "Harvard CS50", "Course", "Beginner", "M",
          "https://cs50.harvard.edu/sql/", "Design tables and query data with SQL.",
          ("Ayman El-Ghazali · SQL", AYMAN_SQL)),
        C("Full application", "Full Stack Open", "University of Helsinki", "Course", "Intermediate", "L",
          "https://fullstackopen.com/en/", "React, Node.js, databases and testing in one complete project course."),
    ],
    "mobile": [
        C("Foundations", "Dart language codelabs", "dart.dev", "Interactive", "Beginner", "S",
          "https://dart.dev/codelabs", "The language behind Flutter, learned through short exercises.",
          yt_search("Dart in Arabic", "كورس دارت Dart بالعربي")),
        C("Flutter", "Write your first Flutter app", "Flutter team", "Docs", "Beginner", "S",
          "https://docs.flutter.dev/get-started/codelab", "Build and run a first app with widgets.",
          yt_search("Flutter in Arabic", "كورس فلاتر Flutter كامل بالعربي")),
        C("Flutter", "Flutter Widget of the Week", "Flutter (official)", "YouTube", "Beginner", "M",
          "https://www.youtube.com/@flutterdev", "Short videos on the building blocks of Flutter UIs."),
        C("Android", "Android Basics with Compose", "Google", "Course", "Beginner", "L",
          "https://developer.android.com/courses/android-basics-compose/course",
          "Kotlin and Jetpack Compose from zero to a published-style app.",
          ("coding with nerds · Android", NERDS)),
        C("Android", "Android & Kotlin tutorials", "Philipp Lackner", "YouTube", "Intermediate", "M",
          "https://www.youtube.com/@PhilippLackner", "Modern Android patterns: architecture, APIs and databases."),
        C("Design", "Material Design 3", "Google", "Docs", "Beginner", "S",
          "https://m3.material.io", "Layout, components and guidelines for good-looking, familiar apps."),
    ],
    "embedded": [
        C("Foundations", "LearnCpp: C++ tutorial", "learncpp.com", "Docs", "Beginner", "L",
          "https://www.learncpp.com", "Variables, pointers, memory and functions: the base for embedded work.",
          ("Elzero Web School · C++ course", ELZERO)),
        C("Electronics", "Electronics textbook", "All About Circuits", "Book", "Beginner", "M",
          "https://www.allaboutcircuits.com/textbook/", "Voltage, current, resistors, transistors and simple circuits."),
        C("Hardware", "Build an 8-bit computer", "Ben Eater", "YouTube", "Intermediate", "M",
          "https://www.youtube.com/@BenEater", "How CPUs, memory and buses work at the hardware level."),
        C("Microcontrollers", "Arduino: Learn", "Arduino", "Docs", "Beginner", "S",
          "https://docs.arduino.cc/learn/", "GPIO, sensors, PWM and serial communication with guided tutorials.",
          yt_search("Keroles Shenouda · Embedded systems", "Keroles Shenouda embedded systems")),
        C("Projects", "ESP32 and sensor projects", "Random Nerd Tutorials", "Docs", "Beginner", "M",
          "https://randomnerdtutorials.com", "Wi-Fi, sensors and displays with step-by-step projects."),
        C("Advanced", "FreeRTOS getting started", "FreeRTOS", "Docs", "Intermediate", "S",
          "https://www.freertos.org", "Tasks, queues and timing in a real-time operating system."),
    ],
    "game-dev": [
        C("Foundations", "Get started with C#", "Microsoft Learn", "Course", "Beginner", "S",
          "https://learn.microsoft.com/en-us/training/paths/get-started-c-sharp-part-1/", "The language used by Unity.",
          ("Ahmed Sabry · Game programming", SABRY)),
        C("Engine", "Unity Essentials", "Unity Learn", "Course", "Beginner", "M",
          "https://learn.unity.com/pathway/unity-essentials", "The editor, scenes, objects and your first interactive project.",
          ("6wrni · Game development", SIXWRNI)),
        C("Programming", "Junior Programmer", "Unity Learn", "Course", "Beginner", "M",
          "https://learn.unity.com/pathway/junior-programmer", "Scripting gameplay, physics, UI and small prototypes.",
          ("Omar Balfaqih · Game development", BALFAQIH)),
        C("Practice", "Unity tutorials", "Brackeys", "YouTube", "Beginner", "M",
          "https://www.youtube.com/@Brackeys", "Beginner-friendly game projects and techniques."),
        C("Second engine", "Your first 2D game", "Godot docs", "Docs", "Beginner", "S",
          "https://docs.godotengine.org/en/stable/getting_started/first_2d_game/index.html", "Build a complete small game in Godot."),
        C("Go deeper", "Game Programming Patterns", "Robert Nystrom", "Book", "Intermediate", "M",
          "https://gameprogrammingpatterns.com", "Clean architecture for game loops, state and performance."),
    ],
    "cloud-devops": [
        C("Foundations", "Linux Journey", "Linux Journey", "Interactive", "Beginner", "S",
          "https://linuxjourney.com", "The command line, permissions and processes.",
          ("Hassouna Academy · Linux & networking", HASSOUNA)),
        C("Tools", "Pro Git book", "Scott Chacon & Ben Straub", "Book", "Beginner", "S",
          "https://git-scm.com/book", "Branches, merging and collaboration workflows.",
          yt_search("Git in Arabic", "كورس جيت Git بالعربي")),
        C("Containers", "Docker: Get Started", "Docker", "Docs", "Beginner", "S",
          "https://docs.docker.com/get-started/", "Images, containers, volumes and Compose.",
          yt_search("Docker in Arabic", "كورس دوكر Docker بالعربي")),
        C("DevOps", "DevOps Bootcamp: Docker, Kubernetes, CI/CD", "TechWorld with Nana", "YouTube", "Intermediate", "L",
          "https://www.youtube.com/@TechWorldwithNana", "How the whole DevOps toolchain fits together."),
        C("Orchestration", "Kubernetes Basics", "Kubernetes", "Docs", "Intermediate", "S",
          "https://kubernetes.io/docs/tutorials/kubernetes-basics/", "Deploy, scale and update an app on a cluster."),
        C("Cloud", "AWS Cloud Practitioner Essentials", "Amazon Web Services", "Course", "Beginner", "S",
          "https://aws.amazon.com/training/digital/aws-cloud-practitioner-essentials/", "Core cloud concepts, services, security and pricing.",
          ("code it with tariq · Azure & cloud", TARIQ)),
    ],
    "blockchain": [
        C("Foundations", "Intro to Ethereum", "ethereum.org", "Docs", "Beginner", "S",
          "https://ethereum.org/en/developers/docs/intro-to-ethereum/", "Accounts, transactions, blocks, gas and the EVM.",
          yt_search("Blockchain explained in Arabic", "شرح البلوك تشين بالعربي للمبتدئين")),
        C("Smart contracts", "CryptoZombies", "CryptoZombies", "Interactive", "Beginner", "S",
          "https://cryptozombies.io", "Learn Solidity by building a small game."),
        C("Smart contracts", "Solidity by Example", "solidity-by-example.org", "Docs", "Beginner", "S",
          "https://solidity-by-example.org", "Short, runnable examples of every core Solidity concept."),
        C("Deep dive", "Cyfrin Updraft: Solidity", "Cyfrin", "Course", "Intermediate", "L",
          "https://updraft.cyfrin.io", "Full smart contract development with testing and tooling."),
        C("Video course", "Solidity, Blockchain and Smart Contract Course", "Patrick Collins", "YouTube", "Beginner", "L",
          "https://www.youtube.com/@PatrickAlphaC", "A very long, hands-on walkthrough, from basics to deployment."),
        C("Security", "Ethernaut", "OpenZeppelin", "Interactive", "Intermediate", "M",
          "https://ethernaut.openzeppelin.com", "A wargame where you break vulnerable contracts to learn how to secure them."),
    ],
    "ui-ux": [
        C("Foundations", "Google UX Design Certificate", "Google · Coursera", "Course", "Beginner", "L",
          "https://www.coursera.org/professional-certificates/google-ux-design",
          "Research, wireframes, prototypes and usability testing in Figma.",
          ("Nour Homsi · Design", HOMSI)),
        C("Principles", "Laws of UX", "lawsofux.com", "Docs", "Beginner", "S",
          "https://lawsofux.com", "The psychology behind interfaces people find easy to use."),
        C("Principles", "10 Usability Heuristics", "Nielsen Norman Group", "Article", "Beginner", "S",
          "https://www.nngroup.com/articles/ten-usability-heuristics/", "The classic checklist for judging any interface."),
        C("Tools", "Figma tutorials", "Figma (official)", "YouTube", "Beginner", "M",
          "https://www.youtube.com/@Figma", "Frames, components, auto layout and prototypes.",
          yt_search("Figma in Arabic", "كورس فيجما Figma بالعربي")),
        C("Visual design", "UI design tutorials", "DesignCourse", "YouTube", "Beginner", "M",
          "https://www.youtube.com/@DesignCourse", "Layout, color, type and building polished screens."),
        C("Accessibility", "Learn Accessibility", "web.dev (Google)", "Course", "Beginner", "S",
          "https://web.dev/learn/accessibility", "Design and build for people with different abilities."),
    ],
}

# ----------------------------------------------------------------- extra resources
# Each item contains only a channel/course name and its direct link.
# The final note field is kept empty to preserve the existing R() data structure.
RESOURCES = {
    "ai-ml": [
        R("Andrew Ng", "YouTube", "English", "Intermediate", "https://www.youtube.com/@AndrewNg", ""),
        R("Andrej Karpathy", "YouTube", "English", "Advanced", "https://www.youtube.com/@AndrejKarpathy", ""),
        R("StatQuest with Josh Starmer", "YouTube", "English", "Beginner", "https://www.youtube.com/@statquest", ""),
        R("3Blue1Brown", "YouTube", "English", "Beginner", "https://www.youtube.com/@3blue1brown", ""),
        R("Menna Moataz", "YouTube", "Arabic", "Beginner", MENNA, ""),
        R("Data Science & Software Engineering Family", "YouTube", "Arabic", "Beginner", DS_FAMILY, ""),
    ],
    "data-analysis": [
        R("Alex The Analyst", "YouTube", "English", "Beginner", "https://www.youtube.com/@AlexTheAnalyst", ""),
        R("Luke Barousse", "YouTube", "English", "Beginner", "https://www.youtube.com/@LukeBarousse", ""),
        R("Guy in a Cube", "YouTube", "English", "Intermediate", "https://www.youtube.com/@GuyInACube", ""),
        R("Maven Analytics", "YouTube", "English", "Beginner", "https://www.youtube.com/@MavenAnalytics", ""),
        R("Ayman El-Ghazali", "YouTube", "Arabic", "Beginner", AYMAN_SQL, ""),
        R("Data Science & Software Engineering Family", "YouTube", "Arabic", "Beginner", DS_FAMILY, ""),
    ],
    "cybersecurity": [
        R("John Hammond", "YouTube", "English", "Intermediate", "https://www.youtube.com/@_JohnHammond", ""),
        R("David Bombal", "YouTube", "English", "Beginner", "https://www.youtube.com/@davidbombal", ""),
        R("NetworkChuck", "YouTube", "English", "Beginner", "https://www.youtube.com/@NetworkChuck", ""),
        R("Professor Messer", "YouTube", "English", "Beginner", "https://www.youtube.com/@professormesser", ""),
        R("Ebrahim Hegazy", "YouTube", "Arabic", "Intermediate", HEGAZY, ""),
        R("TheNewBaghdad", "YouTube", "Arabic", "Beginner", NEWBAGHDAD, ""),
    ],
    "full-stack": [
        R("Traversy Media", "YouTube", "English", "Beginner", "https://www.youtube.com/@TraversyMedia", ""),
        R("Fireship", "YouTube", "English", "Intermediate", "https://www.youtube.com/@Fireship", ""),
        R("Kevin Powell", "YouTube", "English", "Beginner", "https://www.youtube.com/@KevinPowell", ""),
        R("The Net Ninja", "YouTube", "English", "Beginner", "https://www.youtube.com/@NetNinja", ""),
        R("Elzero Web School", "YouTube", "Arabic", "Beginner", ELZERO, ""),
        R("Codezilla", "YouTube", "Arabic", "Beginner", "https://www.youtube.com/@Codezilla", ""),
    ],
    "mobile": [
        R("Flutter (Official)", "YouTube", "English", "Beginner", "https://www.youtube.com/@flutterdev", ""),
        R("Philipp Lackner", "YouTube", "English", "Intermediate", "https://www.youtube.com/@PhilippLackner", ""),
        R("Android Developers", "YouTube", "English", "Beginner", "https://www.youtube.com/@AndroidDevelopers", ""),
        R("Coding with Mitch", "YouTube", "English", "Intermediate", "https://www.youtube.com/@CodingWithMitch", ""),
        R("Coding with Nerds", "YouTube", "Arabic", "Beginner", NERDS, ""),
        R("Hassouna Academy", "YouTube", "Arabic", "Beginner", HASSOUNA, ""),
    ],
    "embedded": [
        R("Ben Eater", "YouTube", "English", "Intermediate", "https://www.youtube.com/@BenEater", ""),
        R("Phil's Lab", "YouTube", "English", "Intermediate", "https://www.youtube.com/@PhilsLab", ""),
        R("Shawn Hymel", "YouTube", "English", "Beginner", "https://www.youtube.com/@ShawnHymel", ""),
        R("Jacob Sorber", "YouTube", "English", "Intermediate", "https://www.youtube.com/@JacobSorber", ""),
        R("Keroles Shenouda", "YouTube search", "Arabic", "Beginner", "https://www.youtube.com/results?search_query=Keroles+Shenouda+Embedded+Systems", ""),
        R("Elzero Web School - C++", "YouTube", "Arabic", "Beginner", ELZERO, ""),
    ],
    "game-dev": [
        R("Brackeys", "YouTube", "English", "Beginner", "https://www.youtube.com/@Brackeys", ""),
        R("Sebastian Lague", "YouTube", "English", "Intermediate", "https://www.youtube.com/@SebastianLague", ""),
        R("Code Monkey", "YouTube", "English", "Beginner", "https://www.youtube.com/@CodeMonkeyUnity", ""),
        R("The Cherno", "YouTube", "English", "Intermediate", "https://www.youtube.com/@TheCherno", ""),
        R("6wrni", "YouTube", "Arabic", "Beginner", SIXWRNI, ""),
        R("Omar Balfaqih", "YouTube", "Arabic", "Beginner", BALFAQIH, ""),
    ],
    "cloud-devops": [
        R("TechWorld with Nana", "YouTube", "English", "Beginner", "https://www.youtube.com/@TechWorldwithNana", ""),
        R("KodeKloud", "YouTube", "English", "Beginner", "https://www.youtube.com/@KodeKloud", ""),
        R("Kelsey Hightower", "YouTube", "English", "Advanced", "https://www.youtube.com/@KelseyHightower", ""),
        R("ByteByteGo", "YouTube", "English", "Intermediate", "https://www.youtube.com/@ByteByteGo", ""),
        R("Code It With Tariq", "YouTube", "Arabic", "Beginner", TARIQ, ""),
        R("Hassouna Academy", "YouTube", "Arabic", "Beginner", HASSOUNA, ""),
    ],
    "blockchain": [
        R("Patrick Collins", "YouTube", "English", "Beginner", "https://www.youtube.com/@PatrickAlphaC", ""),
        R("Dapp University", "YouTube", "English", "Beginner", "https://www.youtube.com/@DappUniversity", ""),
        R("Whiteboard Crypto", "YouTube", "English", "Beginner", "https://www.youtube.com/@WhiteboardCrypto", ""),
        R("Finematics", "YouTube", "English", "Intermediate", "https://www.youtube.com/@Finematics", ""),
        R("CryptoZombies", "Course", "English", "Beginner", "https://cryptozombies.io", ""),
    ],
    "ui-ux": [
        R("Don Norman", "Books / Courses", "English", "Beginner", "https://www.nngroup.com/people/don-norman/", ""),
        R("Nielsen Norman Group", "YouTube", "English", "Beginner", "https://www.youtube.com/@NNgroup", ""),
        R("Mizko", "YouTube", "English", "Intermediate", "https://www.youtube.com/@Mizko", ""),
        R("Femke", "YouTube", "English", "Beginner", "https://www.youtube.com/@FemkeDesign", ""),
        R("Nour Homsi", "YouTube", "Arabic", "Beginner", HOMSI, ""),
        R("Figma in Arabic", "YouTube search", "Arabic", "Beginner", "https://www.youtube.com/results?search_query=Figma+UI+UX+Arabic", ""),
    ],
}
