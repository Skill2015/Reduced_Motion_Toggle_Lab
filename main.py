import pygame
import math
import sys

pygame.init()
WIDTH, HEIGHT = 820, 560
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Reduced Motion Toggle Lab")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 22)
small = pygame.font.SysFont("arial", 16)
motion_enabled = True
paused = False
phase = 0.0
running = True

def button(rect, label, active=False):
    pygame.draw.rect(screen, (37, 99, 235) if active else (71, 85, 105), rect, border_radius=8)
    txt = font.render(label, True, (255,255,255))
    screen.blit(txt, txt.get_rect(center=rect.center))

while running:
    dt = clock.tick(60) / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if pygame.Rect(40, 70, 210, 48).collidepoint(event.pos):
                motion_enabled = not motion_enabled
            elif pygame.Rect(270, 70, 150, 48).collidepoint(event.pos):
                paused = not paused
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE: running = False
            elif event.key == pygame.K_m: motion_enabled = not motion_enabled
            elif event.key == pygame.K_SPACE: paused = not paused

    if motion_enabled and not paused:
        phase += dt * 2.2

    screen.fill((241, 245, 249))
    title = font.render("Reduced Motion Toggle Lab", True, (15, 23, 42))
    screen.blit(title, (40, 25))
    button(pygame.Rect(40,70,210,48), "Motion: ON" if motion_enabled else "Motion: OFF", motion_enabled)
    button(pygame.Rect(270,70,150,48), "Resume" if paused else "Pause", paused)
    pygame.draw.rect(screen, (255,255,255), (40,145,740,340), border_radius=16)
    pygame.draw.rect(screen, (203,213,225), (40,145,740,340), 2, border_radius=16)
    screen.blit(small.render("Animation preview", True, (51,65,85)), (65,165))

    if motion_enabled:
        x = 100 + (phase % 1.0) * 600
        y = 310 + math.sin(phase * 2) * 65
        pygame.draw.circle(screen, (37,99,235), (int(x), int(y)), 28)
        pygame.draw.line(screen, (147,197,253), (100,310), (700,310), 3)
    else:
        pygame.draw.circle(screen, (37,99,235), (400,310), 28)
        pygame.draw.rect(screen, (219,234,254), (335,365,130,42), border_radius=8)
        screen.blit(small.render("Static alternative", True, (30,64,175)), (345,377))

    status = "Paused" if paused else ("Moving animation" if motion_enabled else "Static alternative")
    screen.blit(small.render(f"Current mode: {status}", True, (51,65,85)), (65,450))
    screen.blit(small.render("Click controls | M: toggle motion | Space: pause/resume | Esc: quit", True, (71,85,105)), (40,515))
    pygame.display.flip()

pygame.quit()
sys.exit()
