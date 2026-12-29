import penndraw as pd
import random 
import math 

class Ball: 
  def __init__(self):
    self.radius = 0.03
    self.x = random.uniform(0.1,0.9) #TODO - take a look at this 
    self.y = 0.2
    self.is_game_over = False
    self.touches = 0
    self.score = 0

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
      speed = self.velocity_magnitude() #capture speed, since next line (self.velo_y) changes velocity magnitude before changing self.velo_x
      self.velo_y = speed * math.sin(self.theta(paddle_pass_in))
      self.velo_x = speed * math.cos(self.theta(paddle_pass_in))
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
    pd.text(0.5,0.4, f"final score: {self.score}")
    pd.text(0.5,0.36, f"total paddle touches: {self.touches}")


  def generate_initial_velo(self):
    self.velo_x = 0 #TODO might be a problem
    self.velo_y = 0.01


  def render(self, paddle_pass_in):
    pd.filled_circle(self.x, self.y, self.radius)
    self.x = paddle_pass_in.x
    self.y = 0.1 + self.radius
    
  
  def move(self, paddle_pass_in):
    self.x += self.velo_x
    self.y += self.velo_y
    self.restrict(paddle_pass_in)

  def update(self, paddle_pass_in):
    pd.filled_circle(self.x, self.y, self.radius) #TODO— may need to switch order of lines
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
    self.left_x = pd.mouse_x() - self.width/2 #TODO — even tho self.restrain() corrects, this may cause a flicker effect and lag a little bit
    self.restrain()
    self.x = self.width/2 + self.left_x



class Blocks:
  def __init__(self, x_center, y_center, half_width, half_height, health):
    self.x_center = x_center
    self.y_center = y_center
    self.half_width = half_width
    self.half_height = half_height
    self.health = health

  def check_vertical_collision(self, ball_pass_in):
    #top collision:
    if (self.y_center >= ball_pass_in.radius + ball_pass_in.y >= self.y_center - self.half_height and (ball_pass_in.x + ball_pass_in.radius >= self.x_center - self.half_width and ball_pass_in.x - ball_pass_in.radius <= self.x_center + self.half_width)) and ball_pass_in.velo_y > 0: #ball hits bottom of 
      return True
    elif (self.y_center + self.half_height >= ball_pass_in.y - ball_pass_in.radius >= self.y_center and (ball_pass_in.x + ball_pass_in.radius >= self.x_center - self.half_width and ball_pass_in.x - ball_pass_in.radius <= self.x_center + self.half_width)) and ball_pass_in.velo_y < 0: #ball hits top of block
      return True
    return None

  def check_horizontal_collision(self, ball_pass_in):
    if (self.x_center + self.half_width >= ball_pass_in.x - ball_pass_in.radius >= self.x_center and (ball_pass_in.y + ball_pass_in.radius >= self.y_center - self.half_height and ball_pass_in.y - ball_pass_in.radius <= self.y_center + self.half_height)) and ball_pass_in.velo_x < 0: #ball hits right side of block
      return True
    elif (self.x_center >= ball_pass_in.x + ball_pass_in.radius >= self.x_center - self.half_width and (ball_pass_in.y + ball_pass_in.radius >= self.y_center - self.half_height and ball_pass_in.y - ball_pass_in.radius <= self.y_center + self.half_height)) and ball_pass_in.velo_x > 0: #ball hits left side of block
      return True
    return None
  

  def render(self, ball_pass_in, blocks_pass_in):
    #if isinstance(self, self.__class__): #check if self is a block
      if self.health > 0:
        pd.filled_rectangle(self.x_center, self.y_center, self.half_width, self.half_height)
        pd.set_pen_color(pd.WHITE)
        pd.text(self.x_center, self.y_center, str(self.health))
        pd.set_pen_color(pd.BLACK)
      else:
        #blocks_pass_in.remove(self)
        blocks_pass_in[blocks_pass_in.index(self)] = Blocks(-1, -1, 0, 0, 0) 
        #IMPORTANT - the blocks list does not lose any blocks
      if self.check_vertical_collision(ball_pass_in):
        self.health-=1
        ball_pass_in.velo_y = -ball_pass_in.velo_y
        ball_pass_in.score += 1
      if self.check_horizontal_collision(ball_pass_in):
        self.health-=1
        ball_pass_in.velo_x = -ball_pass_in.velo_x
        ball_pass_in.score += 1



    

def main():
  
  pd.set_canvas_size(512,512)
  ball = Ball()
  paddle = Paddle(0.45, 0.3)
  blocks = [Blocks(0.1*i,0.9, 0.04, 0.02, 1) for i in range(1,10)]
  while not pd.mouse_pressed():
    pd.clear()
    paddle.render()
    ball.render(paddle)
    for block in blocks:
      block.render(ball, blocks)
    pd.advance()

  ball.generate_initial_velo()

  while not ball.is_game_over:
    pd.clear()
    pd.set_pen_color(pd.BLACK)
    pd.text(0.2, 0.95, f"score: {ball.score}")
    paddle.render()
    ball.update(paddle)
    for block in blocks:
      block.render(ball, blocks)
    pd.advance()
  ball.game_over()
  pd.run()

if __name__ == "__main__":
  main()




#TODO — make logic for when ball hits the side of blocks (and top)