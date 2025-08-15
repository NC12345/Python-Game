# Grand Coding Project
# by Nico and Tyler
'''
You are a fabled knight, one of the strongest the world has ever seen. However, one day, a mysterious portal appears and threatens the
peace of the world. Out of the portal come mysterious monsters that have wreaked havoc to the land. With no other option, you have
been ordered to enter the portal and defeat the monsters once and for all. 

Use WASD or the Arrow keys to move
Your player can hold up to 2 weapons, in hotbar slots 1 and 2. Press "1" or "2" or click on the slot to change weapons
To use your weapon, press space. This will send out an attack. It will travel in the direction of your mouse. Use your mouse to AIM.
Your player has health and energy. Your health will regenerate after every round. Your energy regenerates constantly.
If your health reaches 0 you die.

You gain 1 gold for killing an enemy and 10 gold for winning a round. Gold can be converted into increased health and energy.
"M" Buys you 1 more max health
"N" Buys you 1 more max energy

Enemies have random movement but will shoot at you. Touching an enemy will deal 10 damage to you, and getting hit will deal 20 damage to you
There are 4 types of energy: green, blue, orange, and red, each with an increasing amount of health
To clear a level, use you weapon to attack each enemy. Then will lose opacity on taking damage
When all enemies are dead, the level is cleared and you will receive your 10 gold and a chest

Click on the chest to get a weapon
There are unique 10 types of weapons in the game.
As you go up a level, the weapons will get better and better
You can see the rarity and how much energy the weapon uses in the weapon display in the bottom right

After clearing 9 levels, you will reach the boss level.
The boss is very hard to defeat, and only the strongest will survive...

Have fun!

'''

#--------Imports-----------#
import random, math

#--------Game Logic----------#

#Main Player Variables
app.level = [0, 0]
app.health = [100, 100]
app.energy = [50, 50]
app.money = 0
app.items = ["Sword", "", True] #[Item 1, Item 2, 1st Item Selected?]

#Item List
#['item name', damage, range, energyUsage, rarityColor,maxBlobs]
#Rarities: Green, Blue, Gold
app.itemList = [
    ['Sword', 10, 40, 10, 'green',2],
    ['Crossbow', 10, 100, 20, 'green',2],
    ['Excalibur', 50, 40, 20, 'green',3],
    ['Sentinal', 8, 130, 5, 'green',1],
    ['Rifle', 10, 150, 4, 'blue',1],
    ['Eclipse', 15, 100, 5, 'blue',1],
    ['Ice Shuriken', 25, 100, 10, 'blue',3],
    ['Thunderbolt', 50, 200, 50, 'blue',3],
    ['Asterism', 75, 200, 50, 'gold',3],
    ['Bag of Rice', 10, 100, 1, 'gold',1]
]

#Game Generation Check
app.mapMade=False

#Enemy Numbers
app.maxEnemies=10
app.EnemiesLeft=10

#Weapon Drop Check
app.justDroppedWeapon = False
app.touchingDroppedWeapon = False

#Enemy Speed Variables
app.enemySpeed = 2/5
app.bulletSpeed=1

#Player movement record
app.prevX = 200
app.prevY = 200

#---------GUI-----------#

#Stats (Top Left)
statsBackground = Rect(10, 10, 170, 30, fill='tan', border='sienna', opacity=85)
#Health
healthIcon = Group(Oval(22, 25, 15, 9, rotateAngle=55, fill='red'), Oval(28, 25, 15, 9, rotateAngle=-55, fill='red'))
healthBar = Label('100/100', 60, 25)
#Energy
energyIcon = Group(Polygon(92, 16, 86, 25, 90, 25, fill='dodgerBlue'), Polygon(90, 22, 89, 32, 95, 22, fill='dodgerBlue'))
energyBar = Label('50/50', 113, 25)
#Money
moneyIcon = Group(Circle(140, 25, 7.5, fill='gold', border='chocolate', borderWidth=1))
moneyBar = Label(0, 158, 25)

statsGUI = Group(statsBackground, healthIcon, healthBar, energyIcon, energyBar, moneyIcon, moneyBar)

#Level
levelBackground = Rect(280, 10, 60, 30, fill='tan', border='sienna', opacity=85)
levelBar = Label('0 - 0', 310, 25)

#Crest
crestBackground = Circle(360, 25, 15, fill='tan', border='sienna', opacity=85)
crest = Polygon(360, 30, 357, 18, 363, 18)

#RGB Variables for the Crest
app.rgb1 = 0
app.rgb2 = 255
app.rgb3 = 510

#Crest RGB Function
def checkCrestColor(rgb):
    if (rgb>=256 and rgb <=510):
        return 255
    elif (rgb > 510 and rgb <=765):
        return 765 - rgb
    elif (rgb > 765 and rgb <= 1020):
        return 0
    else:
        return rgb
        
def crestColor():
    #Change RGB Values Individually
    app.rgb1+=1
    app.rgb2+=1
    app.rgb3+=1
    
    #Reset if goes beyond rgb limit
    if app.rgb1 > 1020:
        app.rgb1 -= 1020
    if app.rgb2 > 1020:
        app.rgb2 -= 1020
    if app.rgb3 > 1020:
        app.rgb3 -= 1020
    
    #set temp rgb variables
    c1 = app.rgb1
    c2 = app.rgb2
    c3 = app.rgb3

    #Change to sinusoidal function using checkCrestColor
    c1 = checkCrestColor(c1)
    c2 = checkCrestColor(c2)
    c3 = checkCrestColor(c3)

    #change crest function
    crest.fill=rgb(c1, c2, c3)

#How much the crest changes by each rotation
crest.angle = 25
crest.distance = 7.5

#Add point for the crest
def addCrest():
    x, y = getPointInDir(360, 25, crest.angle, crest.distance)
    crest.addPoint(x, y)
    crest.angle+=70

#Combine into group
levelGUI = Group(levelBackground, levelBar, crestBackground, crest)


#Hotbar
hotbarBackgroundSlot1 = Rect(30, 354, 40, 40, fill=None, border='white')
hotbarBackgroundSlot2 = Rect(90, 354, 40, 40, fill=None, border='black')
hotbarLabel1 = Label('1', 38, 365, fill='white')
hotbarLabel2 = Label('2', 98, 365)

hotbarGUI = Group(hotbarBackgroundSlot1, hotbarBackgroundSlot2, hotbarLabel1, hotbarLabel2)

#Weapon Display

weaponDisplayBackground = Rect (275, 360, 100, 30, fill='white', border='sienna', opacity=85)
weaponDisplay = Label('Sword (20)', 325, 375, size=11, fill='limeGreen')

weaponGUI = Group(weaponDisplayBackground, weaponDisplay)

#General GUI Functions

gui = Group(statsGUI, hotbarGUI, levelGUI, weaponGUI)

#Update GUI when run
def updateGUI():
    #Update health, energy, money and level based on 
    healthBar.value = str(app.health[0]) + '/' + str(app.health[1])
    energyBar.value = str(int(app.energy[0])) + '/' + str(app.energy[1])
    moneyBar.value = app.money
    levelBar.value = str(app.level[0]) + ' - ' + str(app.level[1])
    
    #Change which hotbar is highlighted based on which weapon is selected
    if (app.items[2]):
        hotbarBackgroundSlot1.border='white'
        hotbarBackgroundSlot2.border='black'
        hotbarLabel1.fill = 'white'
        hotbarLabel2.fill = 'black'
    else:
        hotbarBackgroundSlot1.border='black'
        hotbarBackgroundSlot2.border='white'
        hotbarLabel1.fill = 'black'
        hotbarLabel2.fill = 'white'
        
    #Update weapon icons
    updatePlayerWeapon()
    updateWeapons()
    
    #Move the GUI to front
    gui.toFront()
    


#----------------------#

#--------Player------#
leftLeg = Rect(201, 214, 4, 4, fill='black', border='gold', borderWidth=1)
rightLeg = Rect(211, 214, 4, 4, fill='black', border='gold', borderWidth=1)
playerBody = Group(Rect(200, 200, 16, 15, fill='black', border='gold', borderWidth=1), Star(208, 207, 8, 7, fill=None, border='gold', borderWidth=1), Rect(206, 205, 4, 4, fill=None, border='red', borderWidth=1.5, rotateAngle=45))
player = Group(leftLeg, rightLeg, playerBody, Rect(201, 190, 14, 12, fill='black', border='gold', borderWidth=1), Rect(204, 193, 8, 4, fill='lightBlue', border='gold', borderWidth=1), Rect(206, 196, 4, 6, fill=None, border='gold', borderWidth=1), Rect(197, 202, 4, 4, fill='black', border='gold', borderWidth=1), Rect(215, 202, 4, 4, fill='black', border='gold', borderWidth=1))

#Make legs move on the function call
player.legStage = 0
def moveLegs():
    #4 Leg stages, each will move leg left or right
    if(player.legStage == 0):
        leftLeg.centerX+=1
    elif (player.legStage==1):
        rightLeg.centerX-=1
    elif (player.legStage==2):
        leftLeg.centerX-=1
    elif (player.legStage==3):
        rightLeg.centerX+=1
    player.legStage+=1
    if (player.legStage>3):
        player.legStage=0

    
#-----------Weapons--------------#

#Weapon record groups
playerWeapon = Group()
hotbar1Icon = Group()
hotbar2Icon = Group()

#Draw Weapon for hotbar
def drawWeapon(x, y, weapon):
    #Draw Sword
    if (weapon == "Sword"):
        return (Group(
            Rect(x-2, y+8, 4, 6),
            Rect(x-3, y-10, 6, 18, fill='silver'),
            Rect(x-5, y+4, 10, 4, fill='blue'),
            Line(x, y-10, x, y+4, lineWidth=0.5),
            Polygon(x-3, y-10, x+3, y-10, x, y-13, fill='silver')
        ))
    #Draw Excalibur
    elif (weapon == "Excalibur"):
        return (Group(
            Rect(x-2, y+8, 4, 6),
            Rect(x-3, y-10, 6, 18, fill='lightBlue'),
            Rect(x-5, y+4, 10, 4, fill='gold'),
            Line(x, y-10, x, y+4, lineWidth=0.5),
            Polygon(x-3, y-10, x+3, y-10, x, y-13, fill='lightBlue')
        ))
    #Draw Ice Shuriken
    elif (weapon == "Ice Shuriken"):
        return (Group(
            Star(x, y, 14, 4, rotateAngle=15, fill='skyBlue'),
            Circle(x, y, 4, border='silver')
        ))
    #Draw Thunderbolt
    elif (weapon == "Thunderbolt"):
        return (Group(
            Polygon(x-6, y+2, x+4, y-12, x+2, y+2, fill='gold'),
            Polygon(x, y-2, x-2, y+14, x+8, y-2, fill='gold')
        ))
    #Draw Eclipse
    elif (weapon == "Eclipse"):
        return (Group(
            Circle(x+2, y+1, 12, fill='white', border="gold", borderWidth=0.5),
            Circle(x-1, y, 10, fill='black')
        ))
    #Draw Crossbow
    elif (weapon == "Crossbow"):
        return (Group(
            Rect(x-6, y-2, 6, 14, rotateAngle=25, fill='sienna'),
            Rect(x-8, y-2, 16, 2, rotateAngle=25, fill='sienna'),
            Arc(x-1, y+2, 10, 20, 0, 180, rotateAngle=-65, fill=None, border='black', borderWidth=1),
            Rect(x-3, y-8, 1, 23, rotateAngle=25, fill='silver')
        ))
    #Draw Rifle
    elif (weapon == "Rifle"):
        return (Group(
            Rect(x-3, y+5, 4, 7, fill='brown', border='black', borderWidth=1, rotateAngle=-20),
            Rect(x-10, y-2, 20, 8, fill='silver', border='black', borderWidth=1, rotateAngle=-35),
            Polygon(x-2, y+15, x-9, y+4, x-16, y+10, fill='brown', border='black', borderWidth=1),
            Rect(x+7, y-8, 10, 4, fill='silver', border='black', borderWidth=1, rotateAngle=-35),
            Rect(x+4, y+2, 4, 8, fill='silver', border='black', borderWidth=1, rotateAngle=-35)
        ))
    #Draw Sentinal
    elif (weapon == "Sentinal"):
        return (Group (
            Polygon(x-10, y+12, x, y-13, x+10, y+12, x, y+4, fill=gradient('skyBlue', 'mediumSpringGreen', 'lime'), border='dodgerBlue', borderWidth=1)
        ))
    #Draw Asterism
    elif (weapon == "Asterism"):
        return (Group (
            Star(x, y, 14, 10, fill=gradient('mediumSlateBlue', 'blueViolet'), roundness=80),
            Circle(x, y, 9, fill=gradient('aqua', 'blueViolet'))
        ))
    #Draw Bag of Rice
    elif (weapon == "Bag of Rice"):
        return (Group(
            Rect(x-8, y-12, 16, 24, rotateAngle=5, fill='white', border='sienna', borderWidth=1),
            Label('Rice', x, y, rotateAngle=-85, size=10)
        ))

#Update weapon icons in hotbar
def updateWeapons():
    #Clear previous icons
    hotbar1Icon.clear()
    hotbar2Icon.clear()
    
    #Loop through each icon
    for item in app.itemList:
        #Check if current item is equal to what is in the hotbar slot, then draw that item
        if (item[0] == app.items[0]):
            hotbar1Icon.add(drawWeapon(50, 374, item[0]))
            
        if (item[0] == app.items[1]):
            hotbar2Icon.add(drawWeapon(110, 374, item[0]))
        
        #Check which item is selected and display the name in the bottom right 
        if (app.items[2]):
            if (item[0] == app.items[0]):
                weaponDisplay.value = item[0] + ' (' + str(item[3]) + ")"
                weaponDisplay.fill = item[4]
        else:  
            if (item[0] == app.items[1]):
                weaponDisplay.value = item[0] + ' (' + str(item[3]) + ")"
                weaponDisplay.fill = item[4]
    #If there are no weapons selected then display "None"
    if ((app.items[2] and not app.items[0]) or (not app.items[2] and not app.items[1])):
        weaponDisplay.value = "None"
        weaponDisplay.fill="black"
            
            
        
#Draw Weapons held by the player hand by taking x y and the weapon type
def drawPlayerWeapon(x, y, weapon):
    #Draw Sword in hand
    if (weapon == 'Sword'):
        return (Group(
            Rect(x+7, y-5, 6, 3, fill='blue'),
            Rect(x+9, y-3, 2, 2, fill='black'),
            Rect(x+9, y-15, 2, 10, fill='silver')
        ))
    #Draw Excalibur
    elif (weapon == 'Excalibur'):
        return (Group(
            Rect(x+7, y-5, 6, 3, fill='yellow'),
            Rect(x+9, y-3, 2, 2, fill='black'),
            Rect(x+9, y-15, 2, 10, fill='lightBlue')
        ))
    #Draw Ice Shuriken
    elif (weapon == "Ice Shuriken"):
        return (Group (
            Star(x+12, y-5, 8, 4, fill='skyBlue', rotateAngle=25),
            Circle(x+12, y-5, 2, fill='silver', border='black', borderWidth=0.5)
            
        ))
    #Draw Thunderbolt
    elif (weapon == "Thunderbolt"):
        return (Group (
            Polygon(x+8, y-5, x+13, y-13, x+13, y-5, fill='gold'),
            Polygon(x+11, y-6, x+10, y+2, x+15, y-6, fill='gold')
        ))
    #Draw Eclipse
    elif (weapon == "Eclipse"):
        return (Group (
            Circle(x+10, y-3, 4, fill='white'),
            Circle(x+9, y-3, 3)   
        ))
    #Draw Crossbow
    elif (weapon == "Crossbow"):
        return (Group (
            Circle(x+13.5, y-8.5, 3, fill=None, border='black', borderWidth=0.5),
            Rect(x+10, y-8, 2, 8, fill='sienna', rotateAngle=25),
            Rect(x+10, y-9, 6, 3, fill='sienna', rotateAngle=25),
            Line(x+10, y-2, x+13, y-9, fill='silver', lineWidth=0.5)
        ))
    #Draw Rifle
    elif (weapon == "Rifle"):
        return (Group(
            Rect(x+13, y-9, 4, 2, rotateAngle=-45, fill='silver'),
            Rect(x+7, y-6, 8, 3, fill='silver', rotateAngle=-45, border='black', borderWidth=0.5),
            Rect(x+7, y-3, 3, 5, fill='sienna', rotateAngle=-45, border='black', borderWidth=0.5),
            Rect(x+12, y-4, 2, 2, rotateAngle=-45, fill='silver', border='black', borderWidth=0.5)
        ))
    #Draw Sentinal
    elif (weapon == "Sentinal"):
        return (Group (
            Polygon(x+5, y-2, x+9, y-10, x+13, y-2, x+9, y-4, fill=gradient('skyblue', 'mediumSpringGreen'))
        ))
    #Draw Asterism
    elif (weapon == "Asterism"):
        return (Group (
            Star(x+12, y-5, 6, 12, fill=gradient('aqua', 'mediumSlateBlue', 'blueViolet'), roundness=80)
        ))
    #Draw Bag of Rice
    elif (weapon == "Bag of Rice"):
        return (Group (
            Rect(x+7, y-6, 6, 8, fill='white', border='sienna', borderWidth=0.5, rotateAngle=15)
        ))

#Update what the player is holding
def updatePlayerWeapon():
    #Clear item
    playerWeapon.clear()
    #Check which weapon is selected and draw that item. Then move the icons to front
    if (app.items[2]):
        if (app.items[0]):
            playerWeapon.add(drawPlayerWeapon(playerBody.centerX, playerBody.centerY, app.items[0]))
            playerWeapon.toFront()
            hotbar1Icon.toFront()
            hotbar2Icon.toFront()
    else:
        if (app.items[1]):
            playerWeapon.add(drawPlayerWeapon(playerBody.centerX, playerBody.centerY, app.items[1]))
            playerWeapon.toFront()
            hotbar1Icon.toFront()
            hotbar2Icon.toFront()

#Draw the attacks that come out of the weapon
def drawAttack(weapon):
    #Draw Sword attack
    if (weapon == "Sword"):
        return (Group (
            Line(190, 200, 210, 200, fill='silver', lineWidth=3),
            Line(180, 210, 190, 200, fill='silver', lineWidth=3),
            Line(210, 200, 220, 210, fill='silver', lineWidth=3)
        ))
    #Draw Excalibur attack
    elif (weapon == "Excalibur"):
        return (Group (
            Line(190, 200, 210, 200, fill='gold', lineWidth=3),
            Line(180, 210, 190, 200, fill='gold', lineWidth=3),
            Line(210, 200, 220, 210, fill='gold', lineWidth=3)
        ))
    #Draw Ice Shuriken attack
    elif (weapon == "Ice Shuriken"):
        return (Group (
            Star(200, 200, 8, 4, fill='skyBlue', rotateAngle=25),
            Circle(200, 200, 2, fill='silver', border='black', borderWidth=0.5)    
        ))
    #Draw Thunderbolt attack
    elif (weapon == "Thunderbolt"):
        return (Group (
            Line (200, 200, 205, 209, fill='gold', lineWidth=3),
            Line (205, 209, 200, 215, fill='gold', lineWidth=3),
            Line(200, 200, 204, 194, fill='gold', lineWidth=3)
        ))
    #Draw Eclipse attack
    elif (weapon == "Eclipse"):
        return (Group (
            Line (195, 200, 205, 200, fill='white', lineWidth=3),
            Line (195, 200, 190, 205, fill='white', lineWidth=3),
            Line (205, 200, 210, 205, fill='white', lineWidth=3)
        ))
    #Draw Crossbow attack
    elif (weapon == "Crossbow"):
        return (Group (
            Line (200, 207, 200, 195, fill='saddleBrown', lineWidth=3),
            RegularPolygon(200, 195, 4, 3, fill='silver')
        ))
    #Draw Rifle attack
    elif (weapon == "Rifle"):
        return (Group (
            Line (200, 203, 200, 197, fill='silver', lineWidth=3)    
        ))
    #Draw Sentinal attack
    elif (weapon == "Sentinal"):
        return (Group (
            Polygon(196, 202, 200, 194, 204, 202, 200, 200, fill=gradient('skyblue', 'mediumSpringGreen'))
        ))
    #Draw Asterism attack
    elif (weapon == "Asterism"):
        return (Group (
            Star(200, 200, 6, 12, fill=gradient('aqua', 'mediumSlateBlue', 'blueViolet'), roundness=80)
        ))
    #Draw Bag of Rice attack
    elif (weapon == "Bag of Rice"):
        return (Group (
            Line (200, 203, 200, 197, fill='white', lineWidth=3)    
        ))
        
#-----------Levels----------#

#Spawn (canvas before the levels start)
app.background = 'limeGreen'

#Flower drawing function
def flower(x, y, color):
    return (Group (
        Rect(x-2, y, 4, 14, fill='darkGreen'),
        Star(x, y, 10, 5, fill=color, roundness=60, rotateAngle=15),
        Circle(x, y, 3, fill='yellow')        
    ))
    
#Intro text
introBackground = Rect(100, 50, 200, 300, fill='white', border='sienna', opacity=80)
title = Label('New Order', 200, 90, size=25, font='cinzel')
line1 = Label('Under the Order of Knights, enter', 200, 130, size=9, font='cinzel')
line2 = Label('and clear the mysterious dungeon.', 200, 150, size=9, font='cinzel')
line3 = Label('WASD/Arrow = Movement', 200, 170, size=9, font='cinzel')
line4 = Label('Space = Basic Attack', 200, 190, size=9, font='cinzel')
line8 = Label('Mouse = AIM', 200, 210, size=9, font='cinzel')
line6 = Label('Q = Drop Weapon', 200, 230, size=9, font='cinzel')
line7 = Label("Good Luck!", 200, 290, size=28, font='cinzel')


#Combine spawn
spawn = Group(introBackground, title, line1, line2, line3, line4, line6, line7, line8, (flower(60, 280, 'mediumSlateBlue')), (flower(250, 30, 'violet')), (flower(65, 100, 'orange')), (flower(360, 250, 'tomato')), flower(190, 360, 'coral'), flower(330, 120, 'darkViolet'), flower(330, 340, 'goldenrod'))

#Death display
death = Group(
    Rect(0, 0, 400, 400, fill='black'),
    Label("You Died! Game Over!", 200, 100, size=30, font='cinzel', fill='red'),
    Image('https://us-tuna-sounds-images.voicemod.net/5bae0629-9456-4497-87fb-f8c5d6a832e0-1673297556530.jpg', 30, 130, width=340, height=200)
)
death.visible=False

#Border
border = Rect(18, 18, 364, 364, fill=None, border='black', opacity=20)

#Portal
portal = Circle(370, 200, 25, fill=gradient('skyBlue', 'navy', 'black', rgb(123, 104, 238)), border=rgb(123, 104, 238), borderWidth=1)



                    
                
                

# room generation
grid = []
def mapMaker():
    # creates 18x18 grid of squares each 20x20 pixels
    # each indiviudal square on the grid can be toggled on/off (fill = red/grey) to represent it being a wall
    # grid is a 2d array (grid[][])
    # this function will only be called ONCE, when the player enteres the first portal
    # after the call, the grid can be reused for future levels
    for i in range(18):
        other =[]
        for j in range(18):
            square=Rect(20*i+20,20*j+20,20,20,borderWidth=0.5,border=None,fill='grey')
            square.blob=False
            square.enemyCanSpawn=True
            square.toBack()
            other.append(square)
        grid.append(other)
        


def newRoom():
    # blob generation and enemy creation in random empty squares
    
    # reset from last room
    for i in range(18):
        for j in range(18):
            grid[i][j].blob=False
            grid[i][j].fill='grey'
            grid[i][j].enemyCanSpawn=True
    
    # creates enemies, makes them invisible, gives them a bullet, and makes enemy able to be summoned later
    for i in range(app.maxEnemies):
        #Create basic enemy
        enemy=Group(Circle(0, 0, 10, fill='blue'))
        enemy.hasSpawned=False
        #center
        enemy.targetX=0
        enemy.targetY=0
        enemy.dx=0
        enemy.dy=0
        enemy.counter=int(random.random()*20)
        enemy.moving=False
        #Enemy Bullet variables
        enemy.bullet=Group(Circle(0,0,5,fill='purple'))
        enemy.bullet.dx=0
        enemy.bullet.dy=0
        enemy.bullet.moving=False
        enemy.bullet.visible=False
        enemy.bullet.time=0
        
        
        
        # how strong each enemy is
        # green is weak, blue is medium, orange is strong and red is very strong
        if ((app.level[0]*10)+app.level[1] < 2):
            #Before lvl 2 mostly easy bots
            enemyLevelRandomizer = [1, 1, 1, 2]
        elif ((app.level[0]*10)+app.level[1] < 4):
            #Harder bots before lvl 4
            enemyLevelRandomizer = [1, 1, 1, 2, 2, 3]
        elif ((app.level[0]*10)+app.level[1] < 6):
            #More lvl 3 bots before level 6
            enemyLevelRandomizer = [1, 2, 2, 3, 3, 3, 4, 4]
        else:
            #Hard bots for remaining levels
            enemyLevelRandomizer = [1, 2, 3, 3, 3, 4, 4, 4, 4]
            
        #Choose random enemy level based on array
        enemyLevel = enemyLevelRandomizer[randrange(len(enemyLevelRandomizer)-1)]
        
        #Assign health and color based on chosen level
        if (enemyLevel == 1):
            enemy.fill='limeGreen'
            enemy.health = 20
            enemy.maxHealth = 20
        elif (enemyLevel == 2):
            enemy.fill='blue'
            enemy.health = 50
            enemy.maxHealth = 50
        elif (enemyLevel == 3):
            enemy.fill='orange'
            enemy.health = 100
            enemy.maxHealth = 100
        elif (enemyLevel == 4):
            enemy.fill='red'
            enemy.health = 200
            enemy.maxHealth = 200
        
        # gives the enemies a mad face
        enemy.add(Circle(-3, -2, 2), Circle(+3, -2, 2), Line(-7, -9, -2, -7), Line(+2, -7, +7, -9), Line(-2, 3, 2, 3))
        # moves them offscreen to be summoned later by adding it to enemies[]
        enemy.centerX=1000
        enemy.centerY=1000
        
        #Add enemy to enemy list
        enemies.append(enemy)
        
    # making new room
    # a blob is a 3x3 wall section
    # they cannot be spawned on the first 2 columns because that's where the player spawns in
    for i in range(3,17):
        for j in range(1,17):
            if not grid[i][j].blob:
                # random chance of being spawned
                rand=int(random.random()*12)
                if rand==0:
                    for k in range(-1,2):
                        for l in range(-1,2):
                            grid[i+k][j+l].blob=True
                            grid[i+k][j+l].fill='red'
                            grid[i+k][j+l].enemyCanSpawn=False
    
    # enemy spawning
    # clearly, enemies can't spawn on the walls
    # random chance of enemies spawning
    # starting from the right
    enemyCounterNumber = 0
    for i in range(17,3,-1):
        for j in range(18):
            if grid[i][j].enemyCanSpawn:
                rand=int(random.random()*15)
                if rand==0:
                    spawnBool=False
                    for enemy in enemies:
                        if not enemy.hasSpawned:
                            enemy.hasSpawned=True
                            enemyCounterNumber+=1
                            spawnBool=True
                            enemy.centerX=grid[i][j].centerX
                            enemy.centerY=grid[i][j].centerY
                            break
                    # spawnbool prevents enemies from spawning adjacent to eachother
                    # since loop goes from right to left and up to down, loop just checks those direction of motion because previous ones will already have been reached
                    if spawnBool:
                        if i>0:
                            grid[i-1][j].enemyCanSpawn=False
                            if j>0:
                                grid[i-1][j-1].enemyCanSpawn=False
                        if j<17:
                            grid[i][j+1].enemyCanSpawn=False
                        if i>0 and j<17:
                            grid[i-1][j+1].enemyCanSpawn=False
    
    # useful variable later to see if all enemies have been killed
    app.enemiesLeft=enemyCounterNumber


#Boss Room

#Laser
lasers = Group (Line(200, -100, 200, 200, fill='red', lineWidth=8), Line(200, 500, 200, 200, fill='red', lineWidth=8), Line(-100, 200, 200, 200, fill='red', lineWidth=8), Line(500, 200, 200, 200, fill='red', lineWidth=8), Circle(200, 200, 10, fill='red'))
#Boss
app.bossRoom = False
boss = Group (Circle(0, 0, 13, fill='black'), Circle(-3, -2, 2, fill='white'), Circle(3, -2, 2, fill='white'), Line(-7, -9, -2, -7, fill='white'), Line(2, -7, 7, -9, fill='white'), Line(-2, 3, 2, 3, fill='white'))
boss.centerX=200
boss.centerY=200
boss.visible=False
#Boss health
boss.maxHealth = 2500
boss.health= boss.maxHealth
boss.healthBar=Rect(0,0,50,10,fill='green',visible=False)
boss.invisBar=Rect(0,0,50,10,fill=None,visible=False,border='white')
#Laser set to starting positions
lasers.visible=False
lasers.rotateAngle=45
lasers.speed = 1
lasers.direction=1
lasers.period = 100

#Show lasers and boss when boss room is spawned
def newBossRoom():
    boss.visible=True
    lasers.visible=True
    app.bossRoom = True
    

    
# enemies
enemies=[]



# enemy movement, bullet shooting
def enemyAI():
    for enemy in enemies:
        # check to make sure enemy has spawned and is not off screen
        if enemy.hasSpawned:
            # enemy shooting
            if not enemy.bullet.moving:
                xDif=player.centerX-enemy.centerX
                yDif=player.centerY-enemy.centerY
                totalDif=math.sqrt(xDif*xDif+yDif*yDif)
                # enemy.bullet.time is a timer per enemy so they don't spam bullets
                if totalDif<100 and enemy.bullet.time>100:
                    enemy.bullet.time=0
                    enemy.bullet.centerX=enemy.centerX
                    enemy.bullet.centerY=enemy.centerY
                    enemy.bullet.visible=True
                    enemy.bullet.moving=True
                    # dx and dy are the velocity components
                    enemy.bullet.dx=app.bulletSpeed*xDif/totalDif
                    enemy.bullet.dy=app.bulletSpeed*yDif/totalDif
                else:
                    enemy.bullet.time+=1
            # bullet movement
            else:
                enemy.bullet.centerX+=enemy.bullet.dx
                enemy.bullet.centerY+=enemy.bullet.dy
                # bounding box of canvas
                if enemy.bullet.centerX>400 or enemy.bullet.centerX<0 or enemy.bullet.centerY>400 or enemy.bullet.centerY<0:
                    enemy.bullet.moving=False
                    enemy.bullet.visible=False
                # collisions with inner walls (blobs)
                gridX=int((enemy.bullet.centerX-20)/20)
                gridY=int((enemy.bullet.centerY-20)/20)
                # checks blobs around in 3x3 square and checks for collisions with blobs and breaks blobs if hit
                for k in range(-1,2):
                    for l in range(-1,2):
                        if gridX+k>=0 and gridX+k<=17 and gridY+l>=0 and gridY+l<=17:
                            if grid[gridX+k][gridY+l].blob and enemy.bullet.hitsShape(grid[gridX+k][gridY+l]):
                                enemy.bullet.moving=False
                                enemy.bullet.visible=False
                                grid[gridX+k][gridY+l].blob=False
                                grid[gridX+k][gridY+l].fill='grey'
                # collisions with player
                if enemy.bullet.hitsShape(playerBody):
                    enemy.bullet.moving=False
                    enemy.bullet.visible=False
                    app.health[0]-=20
                    if (app.health[0] <= 0):
                        death.visible=True
                        death.toFront()
                        app.stop()
                    updateGUI()
                    
                
                    
            # enemy movement
            if enemy.moving:
                # differences used for unit later to dcide speed in correct decision
                xDif=abs(enemy.targetX-enemy.centerX)
                yDif=abs(enemy.targetY-enemy.centerY)
                
                
                # if moving again would put you closer to the target location, otherwie just tp to the target
                if (abs(enemy.centerX-enemy.targetX)>=abs(enemy.centerX+enemy.dx-enemy.targetX) and abs(enemy.centerY-enemy.targetY)>=abs(enemy.centerY+enemy.dy-enemy.targetY)):
                        enemy.centerX+=enemy.dx
                        enemy.centerY+=enemy.dy
                else:
                    enemy.centerX=enemy.targetX
                    enemy.centerY=enemy.targetY
                    enemy.moving=False
            else:
                enemy.counter+=1
                if enemy.counter>=20:
                    enemy.counter=0
                    
                    options=[]
                    # randomize which direction, probability is equal, adapts to number of directions
                    # 1=top,2=left,3=bot,4=right
                    gridX=int((enemy.centerX-20)/20)
                    gridY=int((enemy.centerY-20)/20)
                    if gridX<17:
                        if not grid[gridX+1][gridY].blob:
                            options.append(4)
                    if gridX>0:
                        if not grid[gridX-1][gridY].blob:
                            options.append(2)
                    
                    if gridY<17:
                        if not grid[gridX][gridY+1].blob:
                            options.append(3)
                    if gridY>0:
                        if not grid[gridX][gridY-1].blob:
                            options.append(1)
                    
                    counter=len(options)
                    # loop through options
                    for option in options:
                        num=int(random.random()*counter)
                        if num==0:
                            if option==4:
                                enemy.targetX=grid[gridX+1][gridY].centerX
                                enemy.targetY=grid[gridX+1][gridY].centerY
                            if option==2:
                                enemy.targetX=grid[gridX-1][gridY].centerX
                                enemy.targetY=grid[gridX-1][gridY].centerY
                            
                            if option==3:
                                enemy.targetX=grid[gridX][gridY+1].centerX
                                enemy.targetY=grid[gridX][gridY+1].centerY
                            if option==1:
                                enemy.targetX=grid[gridX][gridY-1].centerX
                                enemy.targetY=grid[gridX][gridY-1].centerY
                            
                            
                            # decides speed and direction with unit vector
                            xDif=enemy.targetX-enemy.centerX
                            yDif=enemy.targetY-enemy.centerY
                            total=xDif*xDif+yDif*yDif
                            total=math.sqrt(total)
                            enemy.dx=app.enemySpeed*xDif/total
                            enemy.dy=app.enemySpeed*yDif/total
                            enemy.moving=True
                            break
                        
                        
                        counter-=1


#Create a health bar over the boss
def bossHealth():
    if app.bossRoom:
        #Turn boss bar on when boss room is true
        boss.healthBar.visible=True
        boss.invisBar.visible=True
        #Move boss bar above boss
        boss.invisBar.centerX=boss.centerX
        boss.invisBar.centerY=boss.centerY-20
        #Boss bar grows/shrinks based on health
        boss.healthBar.width=max(1,boss.invisBar.width*boss.health/boss.maxHealth)
        boss.healthBar.left=boss.invisBar.left
        boss.healthBar.centerY=boss.invisBar.centerY
                    
#----------Chest and Dropped Weapons---------#
droppedWeapons=[]

#Drop weapon
def dropWeapon(slot1):
    itemType=''
    #Get the name of selected item 
    #slot1 checks for which weapon is selected
    if (slot1 and app.items[0]):
        itemType=app.items[0]
        app.items[0] = None
    elif (not slot1 and app.items[1]):
        itemType=app.items[1]
        app.items[1] = None
    
    #check if weapon is present
    if (itemType):
        #draw weapon on the ground and assign it a property of the weapon
        newDroppedWeapon = drawPlayerWeapon(player.centerX, player.centerY, itemType)
        newDroppedWeapon.type = itemType
        #add it to dropped weapons
        droppedWeapons.append(newDroppedWeapon)
        app.justDroppedWeapon = True
        updateGUI()
    pass

#Go through droppedweapons array and clear it
def clearDroppedWeapons():
    for index, weapon in enumerate(droppedWeapons):
        #Clear the drawing
        weapon.clear()
    #Clear the array
    droppedWeapons.clear()

#Level completed graphic
levelClearedBackground = Rect(140, 130, 120, 140, fill='white', border='sienna', opacity=80)
levelClearTitle = Label('Room Cleared', 200, 150, size=14, font='cinzel')
lvlC1 = Label('Click Chest to Open', 200, 170, size=9, font='cinzel')
lvlC2 = Label('(M) +1 Heart for 1 Gold', 200, 190, size=8, font='cinzel')
lvlC3 = Label('(N) +1 Energy for 1 Gold', 200, 210, size=8, font='cinzel')
lvlC4 = Label('Portal to Continue', 200, 240, size=9.5, font='cinzel')

#Chest parts
chestBody = Rect(180, 320, 40, 30, fill='sienna', border='gold')
chestLine = Rect(180, 330, 40, 4, fill='gold')
chestHole = Rect(196, 333, 8, 8, fill='black', border='gold', borderWidth=2)
#Put chest together into proper group
chest = Group(chestBody, chestLine, chestHole)
chest.visible=False

#When level is clear show the graphic and chest
levelClear = Group(levelClearedBackground, levelClearTitle, lvlC1, lvlC2, lvlC3, lvlC4, chest)
levelClear.visible=False
 
#Function for when all enemies are cleared from the room
def clearRoom():
    #Remove red blobs
    for i in range(18):
        for j in range(18):
            grid[i][j].blob=False
            grid[i][j].fill='grey'
            grid[i][j].enemyCanSpawn=False
    #Make boss room elements not visible (If it was a boss room)
    boss.visible=False
    lasers.visible=False
    app.bossRoom=False
    boss.invisBar.visible=False
    boss.healthBar.visible=False
    #Make the level cleared graphic and chest appear
    levelClear.visible=True
    chest.visible=True
    #Add money and restore health
    app.money+=10
    app.health[0] = app.health[1]
    updateGUI()
    #Clear the enemies array
    enemies.clear()
    #Make the portal visible
    portal.visible=True
    portal.toFront()

#Open chest (runs on mouse press)
def openChest():
    #Make the chest invisible
    chest.visible=False
    #If it is before level 10, then run through the weapon progression
    if ((app.level[0]*10)+app.level[1] < 10):
        itemSelection = app.level[1]
    #Or choose a random weapon
    else:
        itemSelection = randrange(1, len(app.itemList)-1)
    #Add the chest drop to the dropped weapons
    chestDrop = drawWeapon(200, 340, app.itemList[itemSelection][0])
    chestDrop.type = app.itemList[itemSelection][0]
    droppedWeapons.append(chestDrop)
        
#-----------MOVEMENT AND ACTIONS-----------#

#Movement
def onKeyHold (keys):
    for key in keys:
        #Save previous movement
        app.prevX = player.centerX
        app.prevY = player.centerY
        #WASD / Arrow key for movement, move the legs of the player
        if (key == 'w' or key == 'up' ):
            player.centerY-=1
            moveLegs()
        if (key == "s" or key == 'down'):
            player.centerY+=1
            moveLegs()
        if (key == "d" or key == 'right'):
            player.centerX+=1
            moveLegs()
        if (key == "a" or key == 'left'):
            player.centerX-=1
            moveLegs()
        #Make sure the weapon the player holds follows the player
        updatePlayerWeapon()
        #Checks if the player is hitting a red obstacle
        bool=False
        if (app.level[0] + app.level[1]):
            gridX=int((player.centerX-20)/20)
            gridY=int((player.centerY-20)/20)
            for k in range(-1,2):
                for l in range(-1,2):
                    if gridX+k>=0 and gridX+k<=17 and gridY+l>=0 and gridY+l<=17:
                        if grid[gridX+k][gridY+l].blob and playerBody.hitsShape(grid[gridX+k][gridY+l]):
                            bool=True
        #If the player hits the border or an obstacle then restore the player to it's previous position
        if (playerBody.hitsShape(border)) or (bool):
            player.centerX=app.prevX
            player.centerY=app.prevY
        #If the player is FULLY inside the portal, then transport the player to the next level
        if (portal.containsShape(playerBody) and portal.visible):
            newRound()

#On key press functions
def onKeyPress (key):
    #Hotbar change slots 1 and 2
    if (key == '1'):
        app.items[2] = True
        updateGUI()
    if (key == '2'):
        app.items[2] = False
        updateGUI()
    #Run drop held weapon
    if (key=='q'):
        dropWeapon(app.items[2])
    #Buy health (1 health = 1 gold)
    if (key=='m'):
        if (app.money>0):
            app.money-=1
            app.health[1]+=1
            app.health[0]+=1
            updateGUI()
    #Buy energy (1 energy = 1 gold)
    if (key=='n'):
        if(app.money>0):
            app.money-=1
            app.energy[1]+=1
            updateGUI()

#Mouse press functions
def onMousePress (mouseX, mouseY):
    #If a hotbar is clicked on, then switch to that weapon
    if (hotbarBackgroundSlot1.contains(mouseX, mouseY)):
        app.items[2] = True
        updateGUI()
    if (hotbarBackgroundSlot2.contains(mouseX, mouseY)):
        app.items[2] = False
        updateGUI()
    #If the chest is there and clicked on then open the chest
    if (chest.visible and chest.hits(mouseX, mouseY)):
        openChest()

#Record mousex and mousey
app.mouseX = 200
app.mouseY = 200

#Update mousex and mousey
def onMouseMove(mouseX, mouseY):
    app.mouseX= mouseX
    app.mouseY = mouseY

#Basic Attack
attacks = []
def onKeyRelease(key):
    #Check if space was released
    if (key == 'space'):
        currentWeaponName = ''
        #Get name for Current Weapon selected
        if (app.items[2] and app.items[0]):
            currentWeaponName = app.items[0]
        elif (not app.items[2] and app.items[1]):
            currentWeaponName = app.items[1]
        
        #Get the current weapon stats (all stats will be within the array)
        currentWeapon = []
        if (currentWeaponName):
            #Loop through the weapons and check if the name matches to the current weapon, if then get the stats
            for weapon in app.itemList:
                if (weapon[0] == currentWeaponName):
                    currentWeapon = weapon
        
        #If the player is holding a weapon then use the stats to make an attack
        if (currentWeapon):
            #check for enough energy
            if (app.energy[0] >= currentWeapon[3]):
                app.energy[0] -= currentWeapon[3]
                updateGUI()
                
                #Use the draw attack function to create the attack
                attack = drawAttack(currentWeapon[0])
                #Add attributes about the attack to the attack drawing such as the angle it will travel at, damage, etc.
                attack.angle=angleTo(player.centerX, player.centerY, app.mouseX, app.mouseY)
                attack.range = currentWeapon[2]
                attack.damage = currentWeapon[1]
                attack.centerX = player.centerX
                attack.centerY = player.centerY
                attack.rotateAngle=attack.angle
                attack.maxBlobs=currentWeapon[5]
                #Append the attack to the attack array
                attacks.append(attack)
            
            
        

#----------GAME UPDATES ON TIME-------------#
app.stepsPerSecond = 100
app.tenthSecondCounter=0
app.fiveSecondCounter=0

def onStep():
    
    
    #Per 1/100 Second
    
    #Update boss health and the crest color
    bossHealth()
    crestColor()
    
    #Update the attacaks
    for index, attack in enumerate(attacks):
        #If the attack still has range
        if (attack.range > 0):
            attack.range-=1
            #Move in set direction
            x, y = getPointInDir(attack.centerX, attack.centerY, attack.angle, 2)
            attack.centerX = x
            attack.centerY = y
            #Destroy blobs in the path
            if app.mapMade:
                gridX=int((attack.centerX-20)/20)
                gridY=int((attack.centerY-20)/20)
                #Loop through the blobs
                for k in range(-1,2):
                    for l in range(-1,2):
                        #Check if it hits the blobs
                        if gridX+k>=0 and gridX+k<=17 and gridY+l>=0 and gridY+l<=17:
                            if grid[gridX+k][gridY+l].blob and attack.hitsShape(grid[gridX+k][gridY+l]):
                                #If it hits the blob then destroy it and replace it with a grey square
                                grid[gridX+k][gridY+l].blob=False
                                grid[gridX+k][gridY+l].fill='grey'
                                attack.maxBlobs-=1
                                #After it destroys more than a maximum of 5 blobs then delete the attack
                                if attack.maxBlobs<=0:
                                    attack.moving=False
                                    attack.visible=False
                                    attack.clear()
                                    attacks.pop(index)
        #If the attack is out of range then delete it
        else:
            attack.clear()
            attacks.pop(index)
    
    #Run the enemy AI Function that determines how the enemies will move
    enemyAI()
    
    #Lasers for boss level
    lasers.period-=1
    #Each laser will move in a certain direction and speed for a certain "period"
    if (lasers.period > 0):
        lasers.rotateAngle += 0.1*lasers.speed*lasers.direction
    #When that period is up then turn the laser around and make it go at a random speed for another set period
    else:
        lasers.period = randrange(100, 600)
        lasers.speed = randrange(3, 5)
        lasers.direction = lasers.direction*-1
    
    
    #Per 1/10 Second
    app.tenthSecondCounter+=1
    if (app.tenthSecondCounter == 10):
        app.tenthSecondCounter=0 
        
        #Move the player and GUI to front and the border to the back
        player.toFront()
        gui.toFront()
        border.toBack()
        
        #Check for how many dropped weapons the player is touching
        weaponCount = 0
        for item in droppedWeapons:
            if (player.hitsShape(item)):
                weaponCount+=1
        
        #If the player is touching a dropped weapon then set the variable to true  
        if (weaponCount):
            app.touchingDroppedWeapon = True
        else:
            app.touchingDroppedWeapon = False
        
        #Run through each dropped weapon
        for index, item in enumerate(droppedWeapons):
            #If the player is touching a dropped weapon and just dropped a weapon, then do nothing (Don't want to pick up what you just dropped)
            if (app.touchingDroppedWeapon and app.justDroppedWeapon):
                pass
            #If the player is not touching a dropped weapon but the justdroppedweapon is still set to true then set it to false
            elif (not app.touchingDroppedWeapon and app.justDroppedWeapon):
                app.justDroppedWeapon = False
            #If the player is touching a dropped weapon and didn't just drop a weapon (then pick it up)
            elif (app.touchingDroppedWeapon and not app.justDroppedWeapon):
                #Get the item the player is hitting
                if (player.hitsShape(item)):
                    #If the fist slot is open then put it in that slot
                    if (not app.items[0]):
                        app.items[0] = item.type
                        #Delete the dropped weapon from droppedweapons array
                        item.clear()
                        droppedWeapons.pop(index)
                        updateGUI()
                        app.justDroppedWeapon=True
                    #If the second slot is open but the first slot was not then put it in that slot
                    elif (not app.items[1]):
                        app.items[1] = item.type
                        item.clear()
                        droppedWeapons.pop(index)
                        updateGUI()
                    #Or else say that the slots are filled
                    else:
                        weaponDisplay.value = "Slots Filled"
                        updateGUI()
        
        #If the boss or the lasers in the boss room hit the player then take away 1 health
        if (app.bossRoom and (lasers.hitsShape(player) or boss.hitsShape(player))):
            app.health[0]-=1
            updateGUI()
            #If the player dies end the game
            if (app.health[0] <= 0):
                death.visible=True
                death.toFront()
                app.stop()
            
        #Run through the enemies
        for index, enemy in enumerate(enemies):
            #If the player hits the enemy then take away 10 health
            if (playerBody.hitsShape(enemy)):
                app.health[0]-=10
                updateGUI()
                #If the player dies end the game
                if (app.health[0] <= 0):
                    death.visible=True
                    death.toFront()
                    app.stop()
            #If an attack hits an enemy
            for index, attack in enumerate(attacks):
                if (enemy.hitsShape(attack)):
                    #Take away enemy health
                    enemy.health -= attack.damage

                    #Take away enemy opacity
                    opacityRatio =  int((99*enemy.health)/enemy.maxHealth)+1
                    if (opacityRatio < 40):
                        opacityRatio=40
                    enemy.opacity=opacityRatio
            #If the enemy dies
            if (enemy.health < 0):
                #Set enemies left -=1
                app.enemiesLeft-=1
                #If the enemy dies then clear the room
                if(app.enemiesLeft <=  0):
                    clearRoom()
                #Enemy is "dead now can't be affected" but still exists in a temporary limbo
                enemy.health=100000
                #Clear enemy bullets and graphics from screen
                enemy.bullet.clear()
                enemy.clear()
                #Reward player with 1 money
                app.money+=1
        
        #Check if attacks hit the boss
        for index, attack in enumerate(attacks):
            #If boss room
            if (app.bossRoom):
                if (boss.hitsShape(attack)):
                    #Take away boss health
                    boss.health -= attack.damage
                #If boss dies then clear the room and make boss bar invisible
                if (boss.health < 0):
                    clearRoom()
                    boss.health = boss.maxHealth
                    boss.healthBar.visible = False
                
            
        #Regenerate energy at a rate dependent on the max energy a player can gave
        if (app.energy[0] < app.energy[1]):
            app.energy[0] += min(app.energy[1]-app.energy[0],0.75+app.energy[1]/200)
            updateGUI()

        
    #Per 5 Second
    app.fiveSecondCounter+=1
    if (app.fiveSecondCounter == 500):
        app.fiveSecondCounter = 0
        #Teleport boss to random location every 5 seconds if boss room
        if (app.bossRoom):
            boss.centerX=randrange(50, 350)
            boss.centerY = randrange(50, 350)

    

#---------------NEW ROUND---------------------#

def newRound():
    #If player has no weapons then give the player a sword
    if (not app.items[0] and not app.items[1]):
        app.items[0] = "Sword"
        updateWeapons()
    #Make spawn, the portal, the level cleared, the chest all invisible
    spawn.visible= False
    portal.visible=False
    levelClear.visible=False
    chest.visible=False
    #Set background to brown like a underground soil
    app.background='saddleBrown'
    #Move the player
    player.centerX=40
    player.centerY=200
    #Make the map if not done so already
    if not app.mapMade:
        mapMaker()
        app.mapMade=True
   
    #Increase the level
    app.level[1] +=1
    #If it is a multiple of 10 level, then run a boss level
    if (app.level[1]>9):
        app.level[0] += 1
        app.level[1] = 0
        newBossRoom()
    #Or just run a normal room
    else:
        newRoom()
    #Add a point to the crest
    addCrest()
    updateGUI()
    #Clear previous attacks
    for index, attack in enumerate(attacks):
        attack.clear()
        attacks.pop(index)
    #Clear dropped weapons
    clearDroppedWeapons()

#-----------GAME START---------------------#

def startGame():
    #Set player location and load in weapons
    updateWeapons()
    player.centerX=40
    player.centerY=200
    

#start the game on run
startGame()
