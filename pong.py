import penndraw as pd
import random 
import math 


class Ball: 
  def __init__(self):
    self.radius = 0.05
    self.x = random.uniform(0.1,0.9)
    self.y = 0.2
    self.generate_initial_velo() # velo_x and velo_y attributes come from this method
    self.is_game_over = False
    self.touches = 0

  def restrict(self, paddle_pass_in):
    if self.x - self.radius <=0: #left wall
      self.velo_x = -self.velo_x

    elif self.x +self.radius >=1: #right wall
      self.velo_x = -self.velo_x

    if self.y - self.radius <=0: #bottom wall
      self.is_game_over = True
    elif self.y +self.radius >=1: #top wall
      self.velo_y = -self.velo_y
    #TODO - make another function for this part of restrict():
    if (self.y - self.radius <= 0.1 #paddle collision
       and self.x + self.radius >= paddle_pass_in.left_x 
       and self.x - self.radius <= paddle_pass_in.left_x + paddle_pass_in.width):
      self.velo_y = self.velocity_magnitude() * math.sin(self.theta(paddle_pass_in))
      self.velo_x = self.velocity_magnitude() * math.cos(self.theta(paddle_pass_in))
      self.touches +=1

  def theta(self, paddle_pass_in):
    base = self.x - paddle_pass_in.x
    hypo = math.sqrt(base**2 + (self.y - 0.1)**2)
    theta = math.acos(base/hypo) #arctan has range from -pi/2 to pi/2 while arccos has range from 0 to pi, so arccos is better
    #for testing purposes: print(f"theta: {theta}, base: {base}, hypo: {hypo}, ball.x: {self.x}, paddle.x: {paddle_pass_in.x}, ball.y: {self.y}")
    return theta

  def velocity_magnitude(self):
    return math.sqrt(self.velo_x**2 + self.velo_y**2)


  def game_over(self):
    pd.clear()
    pd.set_pen_color(pd.RED)
    pd.text(0.5,0.6,"game over")
    pd.text(0.5,0.4, f"you had {self.touches} touches")


  def generate_initial_velo(self):
    self.velo_x = random.uniform(-0.02,0.02)
    self.velo_y = random.uniform(0.01,0.02)
  
  def move(self, paddle_pass_in):
    self.x += self.velo_x
    self.y += self.velo_y
    self.restrict(paddle_pass_in)
  
  def render(self, paddle_pass_in):
    pd.filled_circle(self.x, self.y, self.radius)
    self.move(paddle_pass_in)





class Paddle:
  def __init__(self, left_x, width):
    self.left_x = left_x
    self.width = width

  def restrain(self):
    if self.width + self.left_x >=1:
      self.left_x = 1 - self.width 
    elif self.left_x <=0:
      self.left_x = 0

  def render(self):
    pd.line(self.left_x, 0.1, self.left_x + self.width, 0.1)
    self.move()

  def move(self):
    self.left_x = pd.mouse_x() - self.width/2
    self.x = self.width/2 + self.left_x
    self.restrain()



class Blocks:
  def __init__(self, x_center, y_center, half_width, half_height, health):
    self.x_center = x_center
    self.y_center = y_center
    self.half_width = half_width
    self.half_height = half_height
    self.health = health

  def check_collision(self, ball_pass_in):
    if (ball_pass_in.radius + ball_pass_in.y >= self.y_center - self.half_height and (ball_pass_in.x + ball_pass_in.radius >= self.x_center - self.half_width and ball_pass_in.x - ball_pass_in.radius <= self.x_center + self.half_width)): #ball hits bottom of 
      return True
    return None
  
  #TODO - update function
  def render(self, ball_pass_in):
    if self.health > 0:
      pd.filled_rectangle(self.x_center, self.y_center, self.half_width, self.half_height)
      pd.set_pen_color(pd.WHITE)
      pd.text(self.x_center, self.y_center, str(self.health))
      pd.set_pen_color(pd.BLACK)
    if self.check_collision(ball_pass_in):
      self.health-=1
      ball_pass_in.velo_y = -ball_pass_in.velo_y
    #TODO- update function goes here for blocks



    

def main():
  
  pd.set_canvas_size(512,512)
  ball = Ball()
  paddle = Paddle(0.45, 0.3)
  blocks = [Blocks(0.1*i,0.9, 0.04, 0.02, 5) for i in range(1,10)]
  while not ball.is_game_over:
    pd.clear()
    paddle.render()
    ball.render(paddle)
    for block in blocks:
      block.render(ball)


    pd.advance()
  ball.game_over()
  pd.run()

if __name__ == "__main__":
  main()