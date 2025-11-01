import pgzero
import random

# Window's settings
TITLE = "Alien Jump"
WIDTH = 800
HEIGHT = 600

# Create the player
player = Actor('elements/alien')
player.x = WIDTH/2
player.y = HEIGHT - 150
player.vy = 0
player.on_ground = True
player.run_counter = 0
player.lifes = 3
player.score = 0

# Enemy and state variables
enemies = []
menu = True
music_enabled = True
sounds_enabled = True
wins = False
goal = random.randint(2000, 10000)

# Creating the ground blocks
ground = []
for x in range(0, WIDTH + 64, 16):
    for y in range(5):
        block = Actor('elements/ground')
        block.x = x
        block.y = HEIGHT - (y * 16)
        ground.append(block)

def append_platform(x, y, length):
    for i in range(length):
        block = Actor('elements/ground')
        block.x = x*16 + i*16
        block.y = y*16
        ground.append(block)

# Creating platforms
for i in range(5):
    append_platform(random.randint(0, WIDTH//16), random.randint(20, 30), random.randint(2, 5))

# Load sounds
def play_sound(sound):
    if sounds_enabled:
        try:
            sound.play()
        except Exception as e:
            print(e)

# Play music
def play_music(music_file):
    if music_enabled:
        try:
            music.play(music_file)
        except Exception as e:
            print(e)

def update(dt):
    global player, enemies, wins
    
    if menu or player.lifes <= 0 or wins:
        return
    
    # Verify if player wins
    if(player.score>=goal):
        wins = True

    player.moving = keyboard.left or keyboard.right

    # Player and enemy animation
    if player.moving and player.on_ground:
        player.run_counter = (player.run_counter+1) % 12
        player.image = 'elements/alien2' if player.run_counter >= 6 else 'elements/alien'
    elif not player.moving and player.on_ground:
        player.run_counter = (player.run_counter+1) % 12
        player.image = 'elements/alien3' if player.run_counter >= 6  else 'elements/alien'
    else:
        player.image = 'elements/alien'
        player.run_counter = 0

    for enemy in list(enemies):
        enemy.image = 'elements/enemy2' if (enemy.x // 10) % 4 == 0 else 'elements/enemy'

    # Player movement handling
    if keyboard.left:
        player.x -= 300 * dt
    if keyboard.right:
        player.x += 300 * dt
    if keyboard.down:
        player.vy += 10000 * dt

    # Maintain on screen
    if player.x < 32:
        player.x = 32
    if player.x > WIDTH - 32:
        player.x = WIDTH - 32
        
    # Gravity and vertical movement
    player.vy += 1000 * dt
    player.y += player.vy * dt
    
    # Collision with ground
    for block in ground:
        if player.colliderect(block) and player.vy >= 0:
            player.y = block.y - 16
            player.vy = 0
            player.on_ground = True

    # Rotate player based on movement
    player.angle = -15 if keyboard.right else 15 if keyboard.left else 0

    # Spawn enemies
    if random.random() < dt:
        enemy = Actor('elements/enemy')
        enemy.x = -50 if random.random() < 0.5 else WIDTH + 50
        enemy.y = HEIGHT - 32 - (3 * 16)
        enemy.vel = random.randint(100, 250)
        enemy.direction = 1 if enemy.x < WIDTH/2 else -1
        enemies.append(enemy)

    # Update enemies
    for enemy in list(enemies):
        enemy.x += enemy.vel*enemy.direction*dt

        # Collision
        if enemy.colliderect(player):
            if player.y + 16 < enemy.y:
                # Killed the enemy
                player.score += 100
                player.vy = -400
                enemies.remove(enemy)
                play_sound(sounds.damage_enemy)
            else:
                # Took damage
                player.lifes -= 1
                play_sound(sounds.damage)
                player.image = 'elements/alien_hurt'
                if player.lifes <= 0:
                    play_sound(sounds.death)
                enemies.remove(enemy)

def draw():
    screen.blit('bg', (0, 0))
    
    if menu:
        screen.draw.text("ALIEN JUMP", center=(WIDTH/2, 200), fontsize=80)

        # Draw buttons
        y = 300
        for text in ["PLAY", "MUSIC: " + ("ON" if music_enabled else "OFF"), "SOUNDS: " + ("ON" if sounds_enabled else "OFF"), "EXIT"]:
            box = Rect((WIDTH/2 - 100, y, 200, 50))
            screen.draw.filled_rect(box, (100, 100, 100))
            screen.draw.rect(box, (200, 200, 200))
            screen.draw.text(text, center=(WIDTH/2, y + 25))
            y += 70
        return
    elif wins:
        screen.draw.text("CONGRATULATIONS!\nYOU WIN!\nPRESS <SPACE> TO RESTART OR <ESC> TO GO MAIN MENU", center=(WIDTH/2, HEIGHT/2), fontsize=30)
        play_sound(sounds.win)

    # Draw the game
    for block in ground:
        block.draw()
        
    for enemy in enemies:
        enemy.draw()
        
    if player.lifes > 0:
        player.draw()
        
    # Draw the HUD
    screen.draw.text(f"LIFES: {player.lifes}", (20, 20))
    screen.draw.text(f"SCORE: {player.score}", (20, 50))
    screen.draw.text(f"GOAL: {goal}", (20, 80))
    
    if player.lifes <= 0:
        screen.draw.text("GAME OVER!\nPRESS <SPACE> TO RESTART OR <ESC> TO GO MAIN MENU", center=(WIDTH/2, HEIGHT/2), fontsize=30)

def on_mouse_down(pos):
    global menu, music_enabled, sounds_enabled, enemies
    
    if menu:
        x, y = pos
        # Check button clicks
        if WIDTH/2 - 100 < x < WIDTH/2 + 100:
            if 300 < y < 350:  # PLAY
                menu = False
            elif 370 < y < 420:  # MUSIC
                music_enabled = not music_enabled
                play_music('bg_music')
            elif 440 < y < 490:  # SOUNDS
                sounds_enabled = not sounds_enabled
            elif 510 < y < 550:  # EXIT
                exit()

def on_key_down(key):
    global wins, goal
    if key == keys.UP and player.on_ground:
        player.vy = -500
        player.on_ground = False
        play_sound(sounds.jump)
    elif player.lifes <= 0 and key == keys.SPACE or wins and key == keys.SPACE:
        global enemies
        player.lifes = 3
        player.score = 0
        wins = False
        goal = random.randint(2000, 10000)
        sounds.win.stop()
        enemies = []
        player.x = WIDTH/2
    elif key == keys.ESCAPE:
        global menu
        menu = True