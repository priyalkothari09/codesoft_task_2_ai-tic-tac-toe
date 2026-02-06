# Tic-Tac-Toe AI 🤖❌⭕  

## 📌 CodSoft Artificial Intelligence Internship – Task 2

This project implements an **AI agent for the classic Tic-Tac-Toe game** that plays against a human player.  
The AI uses the **Minimax algorithm**, making it **unbeatable** by always choosing the optimal move.

---

## 🎯 Objective
The goal of this project is to:
- Understand **game theory**
- Learn **search algorithms**
- Implement **optimal decision-making** using Minimax
- Build a human vs AI interactive game

---

## 🛠️ Technologies Used
- **Python 3**
- Core concepts of Artificial Intelligence
- Terminal-based interaction

---

## 🧠 AI Concepts Implemented
- **Minimax Algorithm**
- Game state evaluation
- Optimal move selection
- Turn-based decision making
- Win, lose, and draw state analysis

---

## 🎮 Game Description
- Human player uses **X**
- AI player uses **O**
- The board is represented as a list of 9 positions
- Players take turns until:
  - One player wins, or
  - The game ends in a draw

---

## 📐 Scoring Logic (Minimax)
| Game Result | Score |
|------------|-------|
| AI Wins    | +1    |
| Human Wins| -1    |
| Draw       | 0     |

The AI evaluates all possible future game states and chooses the move that **maximizes its score**, assuming the human player also plays optimally.
