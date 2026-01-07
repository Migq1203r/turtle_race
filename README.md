# 🐢 Turtle Race Betting Game

A simple, interactive racing game built using Python's **Turtle Graphics** library. Users can place a bet on which colored turtle will reach the finish line first.

## 🎮 How it Works

1. When the script runs, a window pops up asking you to enter a color (**Red, Blue, Green, Yellow, Orange, or Pink**).
2. Six turtles line up at the starting gate on the left.
3. Once the bet is placed, the turtles move forward at random speeds.
4. The first turtle to cross the x-coordinate of **215** is declared the winner.
5. The console will tell you if your bet was correct or if you lost.

## 🛠️ Requirements

* **Python 3.x**
* The `turtle` module (usually included in the Python Standard Library).

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-username/turtle-race-game.git
cd turtle-race-game

### 2. Run the game

```bash
python race_turtle.py

```

---

## 📂 Code Structure

* **Setup:** Initializes the screen size () and creates six turtle instances.
* **Initialization:** Uses a list of dictionaries to assign colors and starting positions to each turtle.
* **Game Loop:** A `while` loop runs as long as there is no winner. In each iteration, every turtle moves forward by a random distance between 1 and 10 pixels.
* **Logic:** The `verify_winner` function checks if a turtle's x-coordinate (`xcor`) has reached the finish line.

## 📝 Features to Add (Future Ideas)

* [ ] Add a visual finish line drawn on the screen.
* [ ] Create a scoreboard to keep track of multiple rounds.
* [ ] Allow users to play again without restarting the script.

### Author

Created by [Migq1203r]
