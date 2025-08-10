import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.patches import Rectangle,Circle
import numpy as np
import keyboard
from collections import deque

class SnakeGame:
    def __init__(self):
        self.width = 20
        self.height = 20
        self.snake = deque([(10, 10)])  
        self.direction = (1, 0)  
        self.food = self.generate_food()
        self.score = 0
        self.game_over = False
        
        self.fig, self.ax = plt.subplots(figsize=(8, 8))
        self.ax.set_xlim(-1, self.width)
        self.ax.set_ylim(-1, self.height)
        self.ax.grid(True)
        self.fig.canvas.manager.set_window_title('Snake Game')
        
    def generate_food(self):
        while True:
            food = (np.random.randint(0, self.width),
                   np.random.randint(0, self.height))
            if food not in self.snake:
                return food
    
    def update(self, frame):
        
        
        if keyboard.is_pressed('left') and self.direction != (1, 0):
            self.direction = (-1, 0)
        elif keyboard.is_pressed('right') and self.direction != (-1, 0):
            self.direction = (1, 0)
        elif keyboard.is_pressed('up') and self.direction != (0, -1):
            self.direction = (0, 1)
        elif keyboard.is_pressed('down') and self.direction != (0, 1):
            self.direction = (0, -1)

        elif keyboard.is_pressed('r') and self.game_over:
            self.snake = deque([(10, 10)])  
            self.direction = (1, 0)  
            self.food = self.generate_food()
            self.game_over = False
            self.score = 0

        if self.game_over:
            return []
        
        
        new_head = (
            (self.snake[0][0] + self.direction[0]) % self.width,
            (self.snake[0][1] + self.direction[1]) % self.height
        )
        
        if new_head in self.snake:
            self.game_over = True
            plt.title(f'Game Over! Score: {self.score}')
            return []
        
        self.snake.appendleft(new_head)
        
        if new_head == self.food:
            self.score += 1
            self.food = self.generate_food()
        else:
            self.snake.pop()
        
        self.ax.clear()
        self.ax.set_xlim(-1, self.width)
        self.ax.set_ylim(-1, self.height)
        self.ax.grid(True)
        
        # first = True
        for segment in self.snake:
            self.ax.add_patch(Rectangle((segment[0] - 0.5, segment[1] - 0.5), 1, 1, 
                                      facecolor='green'))
        
        self.ax.add_patch(Rectangle((self.food[0] - 0.5, self.food[1] - 0.5), 1, 1, 
                                   facecolor='red'))
        
        plt.title(f'Score: {self.score}')
        return []

    def run(self):
        ani = animation.FuncAnimation(self.fig, self.update, interval=100)
        plt.show()

if __name__ == "__main__":
    game = SnakeGame()
    game.run()