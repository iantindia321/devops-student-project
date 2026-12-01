
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>DevOps | Deployment Project</title>

        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
                scroll-behavior: smooth;
            }

            body {
                font-family: Arial, sans-serif;
                background: #0b1120;
                color: #f1f5f9;
            }

            nav {
                display: flex;
                justify-content: space-between;
                align-items: center;
                padding: 22px 8%;
                border-bottom: 1px solid #1e293b;
                background: #0b1120;
            }

            .logo {
                font-size: 24px;
                font-weight: bold;
                color: #38bdf8;
            }

            nav a {
                color: #cbd5e1;
                text-decoration: none;
                margin-left: 25px;
            }

            nav a:hover {
                color: #38bdf8;
            }

            .hero {
                min-height: 85vh;
                display: flex;
                flex-direction: column;
                justify-content: center;
                align-items: center;
                text-align: center;
                padding: 60px 20px;
                background:
                    radial-gradient(circle at top, #1e3a8a55, transparent 50%);
            }

            .tag {
                color: #38bdf8;
                background: #13233d;
                border: 1px solid #1e40af;
                padding: 10px 20px;
                border-radius: 50px;
                margin-bottom: 25px;
                font-size: 14px;
            }

            .hero h1 {
                font-size: clamp(38px, 6vw, 70px);
                font-weight: bold;
                margin-bottom: 20px;
            }

            .gradient {
                background: linear-gradient(90deg, #38bdf8, #818cf8, #c084fc);
                -webkit-background-clip: text;
                background-clip: text;
                color: transparent;
            }

            .hero p {
                max-width: 750px;
                color: #94a3b8;
                font-size: 18px;
                line-height: 1.8;
                margin-bottom: 30px;
            }

            .btn {
                display: inline-block;
                padding: 14px 28px;
                border-radius: 8px;
                background: linear-gradient(90deg, #2563eb, #7c3aed);
                color: white;
                text-decoration: none;
                font-weight: bold;
                transition: 0.3s;
            }

            .btn:hover {
                transform: translateY(-3px);
                box-shadow: 0 10px 30px #2563eb55;
            }

            section {
                padding: 70px 8%;
            }

            .section-title {
                text-align: center;
                font-size: 35px;
                margin-bottom: 15px;
            }

            .section-desc {
                text-align: center;
                color: #94a3b8;
                margin-bottom: 45px;
                line-height: 1.7;
            }

            .cards {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
                gap: 25px;
            }

            .card {
                background: #111c30;
                border: 1px solid #24344d;
                padding: 30px;
                border-radius: 15px;
                transition: 0.3s;
            }

            .card:hover {
                transform: translateY(-8px);
                border-color: #38bdf8;
                box-shadow: 0 10px 30px #0ea5e922;
            }

            .card-icon {
                font-size: 38px;
                margin-bottom: 20px;
            }

            .card h3 {
                color: #38bdf8;
                margin-bottom: 15px;
                font-size: 22px;
            }

            .card p {
                color: #94a3b8;
                line-height: 1.7;
                font-size: 15px;
            }

            .pipeline {
                background: #0f172a;
            }

            .steps {
                display: flex;
                flex-wrap: wrap;
                justify-content: center;
                align-items: center;
                gap: 15px;
            }

            .step {
                background: #17243b;
                border: 1px solid #334155;
                padding: 18px 25px;
                border-radius: 10px;
                color: #38bdf8;
                font-weight: bold;
            }

            .arrow {
                color: #64748b;
                font-size: 24px;
            }

            .about {
                text-align: center;
                background: linear-gradient(180deg, #0b1120, #111827);
            }

            .about p {
                max-width: 850px;
                margin: auto;
                color: #94a3b8;
                line-height: 1.9;
            }

            footer {
                text-align: center;
                padding: 30px;
                border-top: 1px solid #1e293b;
                color: #64748b;
            }

            footer span {
                color: #38bdf8;
            }

            @media (max-width: 600px) {
                nav {
                    flex-direction: column;
                    gap: 15px;
                }

                nav a {
                    margin: 0 8px;
                }

                .hero {
                    min-height: 70vh;
                }

                section {
                    padding: 50px 6%;
                }

                .arrow {
                    display: none;
                }
            }
        </style>
    </head>

    <body>

        <nav>
            <div class="logo">DevOps<span class="gradient">.Project</span></div>
            <div>
                <a href="#home">Home</a>
                <a href="#tools">Tools</a>
                <a href="#pipeline">Pipeline</a>
                <a href="#about">About</a>
            </div>
        </nav>

        <section class="hero" id="home">
            <div class="tag">🚀 My DevOps Deployment Project</div>

            <h1>
                Welcome to <span class="gradient">DevOps World</span>
            </h1>

            <p>
                Building, version controlling, containerizing and automating
                applications using modern DevOps tools.
                From source code to deployment, explore my complete DevOps journey.
            </p>

            <a href="#tools" class="btn">Explore DevOps Tools →</a>
        </section>

        <section id="tools">
            <h2 class="section-title">DevOps <span class="gradient">Technology Stack</span></h2>

            <p class="section-desc">
                Technologies used to build, manage and deploy this application.
            </p>

            <div class="cards">

                <div class="card">
                    <div class="card-icon">🐍</div>
                    <h3>Python Flask</h3>
                    <p>
                        Flask is used to develop a lightweight web application
                        with Python and serve the application through a web server.
                    </p>
                </div>

                <div class="card">
                    <div class="card-icon">📦</div>
                    <h3>Git</h3>
                    <p>
                        Git manages source code versions, tracks changes
                        and helps maintain the project development history.
                    </p>
                </div>

                <div class="card">
                    <div class="card-icon">🌐</div>
                    <h3>GitHub</h3>
                    <p>
                        GitHub hosts the project repository and enables
                        collaboration, code management and workflow automation.
                    </p>
                </div>

                <div class="card">
                    <div class="card-icon">🐳</div>
                    <h3>Docker</h3>
                    <p>
                        Docker packages the application and its dependencies
                        into a container for consistent deployment.
                    </p>
                </div>

                <div class="card">
                    <div class="card-icon">⚙️</div>
                    <h3>Ansible</h3>
                    <p>
                        Ansible automates server configuration, application
                        deployment and infrastructure management.
                    </p>
                </div>

                <div class="card">
                    <div class="card-icon">☁️</div>
                    <h3>Deployment</h3>
                    <p>
                        Deploy the application on a server and make it
                        accessible to users through a network.
                    </p>
                </div>

            </div>
        </section>

        <section class="pipeline" id="pipeline">
            <h2 class="section-title">DevOps <span class="gradient">Workflow</span></h2>

            <p class="section-desc">
                A simplified workflow from development to deployment.
            </p>

            <div class="steps">
                <div class="step">Python Flask</div>
                <div class="arrow">→</div>
                <div class="step">Git</div>
                <div class="arrow">→</div>
                <div class="step">GitHub</div>
                <div class="arrow">→</div>
                <div class="step">Docker</div>
                <div class="arrow">→</div>
                <div class="step">Ansible</div>
                <div class="arrow">→</div>
                <div class="step">Deployment</div>
            </div>
        </section>

        <section class="about" id="about">
            <h2 class="section-title">About <span class="gradient">This Project</span></h2>

            <p>
                This project demonstrates how a Python Flask web application
                can be integrated with Git, GitHub, Docker and Ansible to
                understand the fundamentals of version control, containerization,
                configuration management and application deployment.
                It is designed as a practical starting point for learning
                modern DevOps practices.
            </p>
        </section>

        <footer>
            <p>Built with Python Flask | <span>DevOps Learning Project</span></p>
            <p style="margin-top:10px;">Git + GitHub + Docker + Ansible</p>
        </footer>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

