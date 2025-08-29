# snake-game
Endless Snake with Obstacles and Score Logging
A modern, feature-rich version of the classic Snake game, built with Python and Pygame. This project enhances the traditional gameplay with dynamic levels, increasing obstacles, and a robust score-logging system that saves your progress to Excel files.

Features
Full-Screen Gameplay: An immersive experience that utilizes your entire screen.

Dynamic Level Progression: Level up every 5 points, which gradually increases the snake's speed.

Increasing Obstacles: With each new level, a new obstacle appears on the map, adding to the challenge.

Live Score Logging: During gameplay, every point scored is logged with a timestamp to a live_score_record.xlsx file.

Persistent Score History: After each game, your final score, the level you reached, and the date/time are saved permanently in final_score_record.xlsx.

Clean Visuals: Features a pleasant checkered background, a stylized snake, and a clear user interface for score and level tracking.

Tech Stack
Python

Pygame: For game logic, graphics, and user input.

Openpyxl: For reading from and writing to Excel files (.xlsx).

How to Run
Clone the repository:

git clone [https://github.com/your-username/your-repository-name.git](https://github.com/your-username/your-repository-name.git)
cd your-repository-name

Install the dependencies:

pip install -r requirements.txt

Run the game:

python snake_game_updated.py

Press ESC to quit the game at any time. If you lose, press R to restart
