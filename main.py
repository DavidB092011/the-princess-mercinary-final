@namespace
class SpriteKind:
    Taco = SpriteKind.create()

def on_up_pressed():
    global direction
    direction = 2
    princess.set_image(img("""
        . . . . . . . 5 . 5 . . . . . .
        . . . . . f f 5 5 5 f . . . . .
        . . . . f e e e e e e f . . . .
        . . . f e 1 1 1 e 1 e e f . . .
        . . . f e e e e e e e e f . . .
        . . . f e e e e e e e e f . . .
        . . f e e e e e e e e e e f . .
        . . f e e e e e e e e e e f . .
        . b f e e f e e e e f e e f . .
        . f e e f c f f f f c f e e f .
        . . f f d c 3 3 3 3 c d f f . .
        . . f d d c c c c c c d d f . .
        . . . f f c c c c c c f f . . .
        . . . f 3 c c c c c c 3 f . . .
        . . . f f f f f f f f f f . . .
        . . . . . f f . . f f . . . . .
        """))
controller.up.on_event(ControllerButtonEvent.PRESSED, on_up_pressed)

def on_a_pressed():
    global projectile
    if direction == 1:
        projectile = sprites.create_projectile_from_sprite(assets.image("""
            bullet
            """), princess, 0, 1000)
    if direction == 2:
        projectile = sprites.create_projectile_from_sprite(assets.image("""
            bullet
            """), princess, 0, -1000)
    if direction == 3:
        projectile = sprites.create_projectile_from_sprite(assets.image("""
            bullet
            """), princess, -1000, 0)
    if direction == 4:
        projectile = sprites.create_projectile_from_sprite(assets.image("""
            bullet
            """), princess, 1000, 0)
controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)

def on_left_pressed():
    global direction
    princess.set_image(img("""
        . . . . . . 5 . 5 . . . . . . .
        . . . . . f 5 5 5 f . . . . . .
        . . . . f e 2 5 5 e f . . . . .
        . . . f e e e e 1 e e f . . . .
        . . . f e e e e e 1 e f . . . .
        . . . f d f d e e e 1 f . . . .
        . . . f d f d e e e e f f . . .
        . . . f d e d d e e e f e f . .
        . . . . f d d d f f e f f . . .
        . . . . b f f 5 3 f e e e f . .
        . . . . b b b f f f f f f . . .
        . . . . b b b d d f . . . . . .
        . . . . b c b f f f . . . . . .
        . . . . . c c 3 f . . . . . . .
        . . . . . f 3 3 f . . . . . . .
        . . . . . . f f . . . . . . . .
        """))
    direction = 3
controller.left.on_event(ControllerButtonEvent.PRESSED, on_left_pressed)

def on_on_overlap(sprite, otherSprite):
    info.change_score_by(10)
    otherSprite.destroy()
sprites.on_overlap(SpriteKind.player, SpriteKind.Taco, on_on_overlap)

def on_right_pressed():
    global direction
    princess.set_image(img("""
        . . . . . . . . . 5 . 5 . . . .
        . . . . . . . . f 5 5 5 f . . .
        . . . . . . . f e 5 5 2 e f . .
        . . . . . . f e e 1 e e e e f .
        . . . . . . f e 1 e e e e e f .
        . . . . . . f 1 e e e d f d f .
        . . . . . f f e e e e d f d f .
        . . . . f e f e e e d d e d f .
        . . . . . f f e f f d d d f . .
        . . . . f e e e f 3 5 f f b . .
        . . . . . f f f f f f b b b . .
        . . . . . . . . f d d b b b . .
        . . . . . . . . f f f b c b . .
        . . . . . . . . . f 3 c c . . .
        . . . . . . . . . f 3 3 f . . .
        . . . . . . . . . . f f . . . .
        """))
    direction = 4
controller.right.on_event(ControllerButtonEvent.PRESSED, on_right_pressed)

def on_down_pressed():
    global direction
    princess.set_image(img("""
        . . . . . . 5 . 5 . . . . . . .
        . . . . . f 5 5 5 f f . . . . .
        . . . . f 1 5 2 5 1 e f . . . .
        . . . f 1 e e e e e 1 e f . . .
        . . . f e e f f f f e 1 f . . .
        . . . f e f f d d f f e f . . .
        . . f e f d f d d f d f e f . .
        . . f e f d e d d e d f e f . .
        . . f e e f d d d d f e b b . .
        . f e e f c f f f f c b f f b .
        . . f f d c 5 3 3 5 c b f f b .
        . . f d d c c c c c c d b b . .
        . . . f f c c c c c c f b b . .
        . . . f 3 c c c c c c 3 f . . .
        . . . f f f f f f f f f f . . .
        . . . . . f f . . f f . . . . .
        """))
    direction = 1
controller.down.on_event(ControllerButtonEvent.PRESSED, on_down_pressed)

# Eating a strawberry or a cherry gives 1 point
# 
# Eating taco gives 10 points
# 
# If you try to eat the death pill you will lose a life, but gain 15 points.
# 
# Princess, you have 60 seconds and 3 life to finish the game.
def randomAssets():
    global deathpill
    deathpill = sprites.create(img("""
            ........................
            ........................
            ........................
            ........................
            ..........ffff..........
            ........ff7777ff........
            .......f77777777f.......
            .......f77777777f.......
            ......f7777777777f......
            ......f7777777777f......
            ......f7777777777f......
            ......f777f77f777f......
            ......f777f77f777f......
            .......f77777777f.......
            ......fff777777fff......
            .....f777ffffff777f.....
            ....f7f7f7f66f7f7f7f....
            .....f.f.f6666f.f.f.....
            ..........ffff..........
            ........................
            ........................
            ........................
            ........................
            ........................
            """),
        SpriteKind.enemy)
    deathpill.x = randint(0, scene.screen_width())
    deathpill.y = randint(0, scene.screen_height())
    deathpill.follow(princess, 15)

def on_on_overlap2(sprite2, otherSprite2):
    sprites.destroy(sprite2)
    sprites.destroy(otherSprite2)
    info.change_countdown_by(0.5)
    info.change_score_by(1)
sprites.on_overlap(SpriteKind.projectile, SpriteKind.enemy, on_on_overlap2)

def on_on_overlap3(sprite3, otherSprite3):
    info.change_life_by(-1)
    otherSprite3.destroy()
sprites.on_overlap(SpriteKind.player, SpriteKind.enemy, on_on_overlap3)

deathpill: Sprite = None
projectile: Sprite = None
princess: Sprite = None
direction = 0
direction = 1
info.set_life(5)
info.start_countdown(60)
princess = sprites.create(img("""
        . . . . . . 5 . 5 . . . . . . .
        . . . . . f 5 5 5 f f . . . . .
        . . . . f 1 5 2 5 1 e f . . . .
        . . . f 1 e e e e e 1 e f . . .
        . . . f e e f f f f e 1 f . . .
        . . . f e f f d d f f e f . . .
        . . f e f d f d d f d f e f . .
        . . f e f d e d d e d f e f . .
        . . f e e f d d d d f e b b . .
        . f e e f c f f f f c b f f b .
        . . f f d c 5 3 3 5 c b f f b .
        . . f d d c c c c c c d b b . .
        . . . f f c c c c c c f b b . .
        . . . f 3 c c c c c c 3 f . . .
        . . . f f f f f f f f f f . . .
        . . . . . f f . . f f . . . . .
        """),
    SpriteKind.player)
princess.set_stay_in_screen(True)
scene.set_background_color(12)
controller.move_sprite(princess)

def on_update_interval():
    randomAssets()
game.on_update_interval(2000, on_update_interval)
