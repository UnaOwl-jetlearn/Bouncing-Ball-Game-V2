import pgzrun

WIDTH = 800
HEIGHT = 500

score = 0
speedx = 2
speedy = 2

ball = Actor("beach_ball.png")
ball.pos = (400,50)
bat = Rect((200,450),(150,40))


def update():
    global score
    global speedx,speedy

    ball.x += speedx
    ball.y += speedy
    if keyboard.right:
        bat.x += 5
    if keyboard.left:
        bat.x += -5
    
    if ball.right > WIDTH:
      speedx = -speedx
    if ball.left < 0:
        speedx = -speedx
    if ball.colliderect(bat):
        speedy = -speedy
    if ball.top < 0:
      speedy = -speedy


    if ball.colliderect(bat):
        score = score + 1
    elif ball.bottom > HEIGHT:
         score = score - 1
         ball.pos = (400, 50)
    



def draw():
    screen.fill("darkgrey")
    ball.draw() 
    screen.draw.filled_rect((bat), color = "darkred")

    screen.draw.text("Score: "+ str(score), (10,10), color = "black")

pgzrun.go()
