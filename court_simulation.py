import pygame, sys, textwrap, math

pygame.init()

# ---------------- WINDOW ----------------
WIDTH, HEIGHT = 1500, 850
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Court Agent Simulation")

clock = pygame.time.Clock()
FONT = pygame.font.SysFont("segoeui", 16)
BIG = pygame.font.SysFont("segoeui", 22, bold=True)
TITLE = pygame.font.SysFont("segoeui", 28, bold=True)

# ---------------- COLORS ----------------
TEXT = (25,25,25)
WHITE = (255,255,255)
GREEN = (220,242,228)
BORDER = (60,120,80)

# ---------------- BACKGROUND ----------------
court_bg = pygame.image.load("assets/courtroom.png").convert()
court_bg = pygame.transform.scale(court_bg, (880, 820))

# ---------------- IMAGE LOADER ----------------
def load_char(path, scale):
    img = pygame.image.load(path).convert_alpha()
    w,h = img.get_size()
    return pygame.transform.scale(img, (int(w*scale), int(h*scale)))

# ---------------- CHARACTER SCALE (SMALLER) ----------------
SPRITE_SCALE = 0.32

sprites = {
    "Judge": load_char("assets/judge.png", SPRITE_SCALE),
    "Plaintiff": load_char("assets/plaintiff.png", SPRITE_SCALE),
    "Defendant": load_char("assets/defendant.png", SPRITE_SCALE),
    "Lawyer L": load_char("assets/lawyer.png", SPRITE_SCALE),
    "Lawyer R": load_char("assets/lawyer.png", SPRITE_SCALE),
}

# ---------------- SEAT POSITIONS (FIXED) ----------------
actors = {
    "Judge": {"pos":[410,-120], "target":[410,110]},
    "Plaintiff":{"pos":[-80,260], "target":[300,260]},
    "Defendant":{"pos":[920,260], "target":[520,260]},
    "Lawyer L":{"pos":[-80,340], "target":[250,340]},
    "Lawyer R":{"pos":[920,340], "target":[600,340]},
}

# ---------------- STORY ----------------
dialogue = [
("Judge","Court is now in session."),
("Plaintiff","The accused stole industrial machinery from our warehouse."),
("Lawyer L","We submit CCTV footage and verified transaction logs as evidence."),
("Defendant","I admit my actions and sincerely request leniency."),
("Lawyer R","The accused returned all equipment and cooperated fully."),
("Judge","The court has reviewed the facts, intent, and legal precedents.")
]

conversation_log=[]
state="walk"
current=0
timer=0
step=0

# ---------------- UI ----------------
def speech_bubble(text,x,y):
    lines=textwrap.wrap(text,30)
    pad=10
    h=len(lines)*18+pad*2
    w=max([FONT.size(l)[0] for l in lines])+pad*2
    r=pygame.Rect(x-w//2,y-h-22,w,h)
    pygame.draw.rect(screen,WHITE,r,border_radius=10)
    pygame.draw.rect(screen,(0,0,0),r,2,border_radius=10)
    pygame.draw.polygon(screen,WHITE,[(x,y-4),(x-7,y-18),(x+7,y-18)])
    ty=r.y+pad
    for l in lines:
        screen.blit(FONT.render(l,True,TEXT),(r.x+pad,ty))
        ty+=18

def transcript_panel():
    panel=pygame.Rect(930,30,540,790)
    pygame.draw.rect(screen,GREEN,panel,border_radius=26)
    pygame.draw.rect(screen,BORDER,panel,4,border_radius=26)
    screen.blit(TITLE.render("Court Transcript",True,TEXT),(panel.x+24,22))

    y=80
    for sp,tx in conversation_log[-14:]:
        screen.blit(BIG.render(sp,True,(40,90,60)),(panel.x+24,y))
        y+=24
        for line in textwrap.wrap(tx,46):
            screen.blit(FONT.render(line,True,TEXT),(panel.x+34,y))
            y+=19
        y+=10

# ---------------- MAIN LOOP ----------------
run=True
while run:
    clock.tick(60)
    step+=1
    screen.fill((150,210,160))

    # LEFT: COURTROOM
    screen.blit(court_bg,(20,15))

    # WALK-IN
    if state=="walk":
        arrived=True
        for p in actors.values():
            dx=p["target"][0]-p["pos"][0]
            dy=p["target"][1]-p["pos"][1]
            if abs(dx)>1 or abs(dy)>1:
                p["pos"][0]+=dx*0.06
                p["pos"][1]+=dy*0.06
                arrived=False
        if arrived:
            state="talk"

    # DRAW CHARACTERS (ONLY IN COURT)
    for name,data in actors.items():
        bob = math.sin(step*0.25)*1.5 if state=="walk" else 0
        screen.blit(sprites[name],(int(data["pos"][0]),int(data["pos"][1]+bob)))

    # TALKING
    if state=="talk":
        speaker,text = dialogue[current]
        ax,ay = actors[speaker]["pos"]
        speech_bubble(text, ax+22, ay)
        transcript_panel()

        timer+=1
        if timer==10:
            conversation_log.append((speaker,text))
        if timer>240:
            timer=0
            current+=1
            if current>=len(dialogue):
                state="end"

    # RIGHT PANEL ALWAYS CLEAN
    if state!="talk":
        transcript_panel()

    for e in pygame.event.get():
        if e.type==pygame.QUIT:
            run=False

    pygame.display.flip()

pygame.quit()
sys.exit()
