🕵️ AI Detective: The Agent Orchestrator Game
Welcome to AI Detective, an interactive web-based game designed to teach the core principles of AI Agent and Tool Orchestration. Players take on the role of an AI Architect, tasked with designing the correct sequence of tool calls to solve a murder mystery.

This game serves as a hands-on, educational exercise to demonstrate why the order of operations, data dependencies, and filtering out irrelevant information are critical for building effective AI agents.

✨ Features
Interactive Gameplay: Drag-and-drop interface to build and test your investigative workflow.

Multiple Cases: Solve different murder mysteries, each with a unique set of tools and a logical sequence.

Three Difficulty Levels:

🎓 Easy: Provides helpful hints if you use a tool in the wrong order.

💼 Medium: The standard experience with no hints.

🔥 Hard: Introduces irrelevant "Red Herring" tools and dangerous "Trap" tools that you must identify and discard.

Dynamic Animations: Each tool use is accompanied by "movie-like" ASCII art animations to bring the investigation to life.

Educational Focus: Built as a classroom-friendly exercise to make abstract AI concepts tangible and fun.

📂 Project Structure
The project is organized into a modular structure to separate the UI, game logic, and story content.

.
├── app/
│   ├── app.py              # The main Streamlit UI application
│   ├── game_engine.py      # Core logic for running the game simulation
│   ├── plots.py            # Contains all story plots, tools, and narrative content
│   └── animations.py       # Contains all ASCII art animations
├── .streamlit/
│   └── config.toml         # Streamlit configuration (e.g., to hide the menu)
├── Dockerfile              # Instructions to build the production Docker image
└── requirements.txt        # Python package dependencies

🐳 How to Run & Deploy with Docker
This project is designed to be run as a container, which is the easiest way to handle all dependencies. This method works for both local testing and deploying to a cloud service.

1. Build the Docker Image

From the root of the project directory, run the build command:

docker build -t ai-detective-game .

2. Run the Docker Container Locally

Once the image is built, run it on your local machine to test:

docker run -p 8501:8501 ai-detective-game

You can then access the game in your browser at http://localhost:8501.

3. Deploy to the Cloud

To deploy the game on a service like AWS App Runner or Google Cloud Run:

Push the Image: Push your built Docker image to a container registry (e.g., Docker Hub, Amazon ECR, Google Artifact Registry).

Create a Service: In your cloud provider's console, create a new service and point it to the image you just pushed.

Configure the Port: Ensure the service is configured to listen on port 8501.

The cloud provider will handle the rest, giving you a public URL where anyone can play the game.

