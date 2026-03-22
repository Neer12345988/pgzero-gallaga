import pgzrun
import random

WIDTH = 1200
HEIGHT = 600
TITLE = "Gallaga"
CENTRE_X = 600
CENTRE_Y = 300
CENTRE = (CENTRE_X, CENTRE_Y)

is_game_over = False
score = 0
lives = 3
enemies = []
bullets = []
SPEED = 5

# Create the player
player = Actor("defender")
player.pos = (CENTRE_X, HEIGHT - 60)

# Create the enemies
def create_enemies():
    for i in range(8):
        enemy = Actor("enemy")
        enemy.x = random.randint(0, WIDTH - 80)
        enemy.y = random.randint(-100, 0)
        enemies.append(enemy)

# Display the score
def score_display():
    screen.draw.text(f"Score: {score}", (50, 30))
    screen.draw.text(f"Lives left: {lives}", (50, 60))

def on_key_down(key):
    if key == keys.SPACE:
        bullet = Actor("bullet")
        bullet.x = player.x
        bullet.y = player.y - 50
        bullets.append(bullet)

def draw():
    if lives > 0:
        screen.clear()
        screen.fill("#1919cb")
        player.draw()
        for enemy in enemies:
            enemy.draw()
        for bullet in bullets:
            bullet.draw()
        score_display()
    else:
        game_over_screen()

def update():
    global score, lives

    if keyboard.left:
        player.x -= 5
        if player.x <= 0:
            player.x = 0
    
    elif keyboard.right:
        player.x += 5
        if player.x >= WIDTH:
            player.x = WIDTH

    # Move bullets

    for bullet in bullets:
        if bullet.y <= 0:
            bullets.remove(bullet)
        else:
            bullet.y -= 10
        
    # Move enemies
    
    for enemy in enemies:
        if enemy.y >= HEIGHT:
           enemy.x = random.randint(0, WIDTH - 80)
           enemy.y = random.randint(-100, 0) 

        else:
            enemy.y += 5
        # Check if enemy has been shot
        for bullet in bullets:
            if enemy.colliderect(bullet):
                if lives > 0:
                    enemies.remove(enemy)
                    bullets.remove(bullet)
                    score += 10
                    sounds.eep.play()
                else:
                    score += 0
                    

        # Check if defender has been attacked
        if enemy.colliderect(player):
            lives -= 1
            if lives > 0:
                enemies.remove(enemy)
            if lives == 0:
                is_game_over = True

    # Keep creating enemies
    if len(enemies) < 8:
        enemy = Actor("enemy")
        enemy.x = random.randint(0, WIDTH - 80)
        enemy.y = random.randint(-100, 0)
        enemies.append(enemy)

def game_over_screen():
    screen.clear()
    screen.fill("#000000")
    screen.draw.text("GAME OVER", (CENTRE_X - 100, CENTRE_Y), fontsize = 60, color = "#fc1111")
    screen.draw.text(f"Score: {score}", (CENTRE_X - 100, CENTRE_Y + 50), fontsize = 30, color = "#fc1111")
    screen.draw.text("Press SPACE to play again", (CENTRE_X - 100, CENTRE_Y + 70), fontsize = 24, color = "#fc1111")
    if keyboard.SPACE:
        restart_game()

def restart_game():
    global bullets, lives, score, enemies
    score = 0
    lives = 3
    enemies = []
    bullets = []
    for i in range(8):
        enemy = Actor("enemy")
        enemy.x = random.randint(0, WIDTH - 80)
        enemy.y = random.randint(-100, 0)
        enemies.append(enemy)
    

pgzrun.go()