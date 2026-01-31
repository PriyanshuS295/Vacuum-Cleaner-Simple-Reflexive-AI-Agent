# Vacuum-Cleaner-Simple-Reflexive-AI-Agent
🧹 Vacuum Cleaner – Simple Reflex Agent (AI Lab Project)
📌 Project Overview

This project implements a Simple Reflexive AI Agent in the form of a Vacuum Cleaner operating in a GUI-based grid environment.
The agent perceives its surroundings and reacts immediately using predefined condition–action rules to clean dirt while avoiding obstacles placed randomly in the environment.

The project demonstrates fundamental Artificial Intelligence concepts, especially Simple Reflex Agents, agent–environment interaction, and reactive decision-making.

🎯 Objectives

To understand the working of a Simple Reflex Agent

To simulate an intelligent vacuum cleaner in a dynamic environment

To visualize agent behavior using a graphical interface

To handle random dirt and obstacle generation

To measure agent performance using real-time metrics

🛠️ Technologies Used

Programming Language: Python

GUI Library: Tkinter / Pygame (as implemented)

Concepts: Artificial Intelligence, Simple Reflex Agent, Reactive Systems

🧠 Agent Description

The vacuum cleaner acts as a Simple Reflex Agent, meaning:

Actions depend only on the current percept

No memory of past states is used

Decisions are based on condition–action rules

The agent avoids obstacles and cleans dirt efficiently

🌍 Environment Details

Type: Grid-based GUI environment

Dirt Generation: Random

Obstacle Placement: Random

Visibility: Fully observable

Environment Elements:

🧹 Vacuum Cleaner (Agent)

🟫 Dirt cells

⛔ Obstacles (blocked cells)

⚙️ Actions Performed by Agent

⬅️ Move Left

➡️ Move Right

⬆️ Move Up

⬇️ Move Down

🧹 Clean dirt (when present)

🚫 Avoid obstacles (movement restricted)

🧠 Obstacle Avoidance Logic

Obstacles are placed randomly at the start

The agent:

Detects obstacles in adjacent cells

Avoids moving into blocked positions

Selects valid alternative movements

This showcases reactive intelligence in a constrained environment.

🖥️ GUI Features

The graphical interface includes:

Grid-based visual environment

Real-time agent movement

Visible dirt and obstacle cells

Control Buttons:

▶️ Start – Begins the cleaning process

⏸️ Pause – Pauses agent execution

🔄 Reset – Resets environment, dirt, and obstacles

⚡ Speed Control – Adjusts agent movement speed

📊 Performance Metrics Displayed

Current Status (Running / Paused / Completed)

Total Number of Moves

Cleaning Progress Percentage (%)

Live visual updates
