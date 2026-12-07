import math 
import pygame

#Constant values
M = 1.0
m = 0.2
l = 1.5
g = 9.81
force_push = 18.0

#Initial conditions
x = 0.0
v = 0.0
theta = math.radians(9.0)
w = 0.0 

#function to calculate accelerations

def find_accelerations(theta,w,F):
    sin_t = math.sin(theta)
    cos_t = math.cos(theta)

    denom = M + m * sin_t * sin_t

    x_acceleration = (F + m *l * sin_t * w * w - m * g * sin_t * cos_t) / denom
    theta_acceleration = (g * sin_t - x_acceleration * cos_t) / l

    return x_acceleration, theta_acceleration 

def rk4_step(x,v,theta,w,F,dt):
    ax1 , at1 = find_accelerations(theta,w,F)
    k1_x = v
    k1_v = ax1
    k1_t = w
    k1_w = at1

    v2 = v + 0.5 * dt * k1_v
    t2 = theta + 0.5 * dt * k1_t
    w2 = w +  0.5 * dt * k1_w

    ax2, at2 = find_accelerations(t2,w2,F)
    k2_x = v2
    k2_v = ax2
    k2_t = w2
    k2_w = at2

    v3 = v + 0.5 * dt * k2_v
    t3 = theta + 0.5 * dt * k2_t
    w3 = w + 0.5 * dt * k2_w

    ax3,at3 = find_accelerations(t3,w3,F)
    k3_x = v3
    k3_v = ax3
    k3_t = w3
    k3_w = at3

    v4 = v + dt * k3_v
    t4 = theta + dt * k3_t
    w4 = w + dt * k3_w

    ax4,at4 = find_accelerations(t4,w4,F)
    k4_x = v4
    k4_v = ax4
    k4_t = w4
    k4_w = at4

    new_x = x + (dt / 6.0) * (k1_x + 2.0 * k2_x + 2.0 * k3_x + k4_x)
    new_v = v + (dt / 6.0) * (k1_v + 2.0 * k2_v + 2.0 * k3_v + k4_v)
    new_theta = theta + (dt / 6.0) * (k1_t + 2.0 * k2_t + 2.0 * k3_t + k4_t)
    new_w = w + (dt / 6.0) * (k1_w + 2.0 * k2_w + 2.0 * k3_w + k4_w)

    return new_x, new_v, new_theta, new_w


pygame.init()

font = pygame.font.SysFont("consolas", 17)
small_font = pygame.font.SysFont("consolas", 14)

screen = pygame.display.set_mode((800, 500))
clock = pygame.time.Clock()

scale = 100
floor_y = 350

def draw_pendulum(x,theta,l):
    
    screen.fill((255, 255, 255))
    pygame.draw.line(screen, (0,0,0), (0,floor_y), (800,floor_y),3)

    car_x = int(400 + x * scale)
    car_y = floor_y  - 15
    pygame.draw.rect(screen, (0,0,255), (car_x -30 , car_y - 15, 60, 30))

    top_x = int(car_x + l * math.sin(theta) * scale)
    top_y = int(car_y - l * math.cos(theta) * scale)

    pygame.draw.line(screen, (0 ,0 ,0) , (car_x, car_y), (top_x,top_y), 4)
    pygame.draw.circle(screen, (220,40,40), (top_x,top_y) ,12)
    
    for step in range(-8,9):
         meter = step * 0.5
         meter_x = int(400 + meter * scale)

         if step % 2 == 0:
              color = (220,40,40) if step == 0 else (90,90,90)
              tick_h = 14 if step == 0 else 10
              pygame.draw.line(screen,color, (meter_x,floor_y), (meter_x,floor_y + tick_h),2)

              label = small_font.render(f"{int(meter)}m", True, color)
              screen.blit(label, (meter_x - label.get_width() // 2, floor_y +18))
         else:
              pygame.draw.line(screen, (170,170,170),(meter_x,floor_y),(meter_x,floor_y +6),1)

    info_text = small_font.render(
         "[0] Manual Mode (R/L) | [1] Mode 1 (Any x) | [2] Mode 2 (Origin) | [SPACE] Reset",
         True, (70,70,70))
    screen.blit(info_text, (400 - info_text.get_width() // 2, 465))
               
    pygame.display.flip()


dt = 1.0 / 60.0
running = True

mode = 0

def reset_state():
     return 0.0,0.0,math.radians(9.0),0.0
    
while running:

    for event in pygame.event.get():
         if event.type == pygame.QUIT:
                running = False
         if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                x,v,theta,w = reset_state()
            elif event.key == pygame.K_0:
                mode = 0
                x,v,theta,w = reset_state()
            elif event.key == pygame.K_1:
                mode = 1
                x,v,theta,w = reset_state()
            elif event.key == pygame.K_2:
                mode = 2
                x,v,theta,w = reset_state()            
    

    keys = pygame.key.get_pressed()
   
    F = 0.0
    if mode == 0: 
        if keys[pygame.K_r]:
                F = force_push
        if keys[pygame.K_l]:
                F = -force_push
    elif mode == 1:
        F = 2.39 * v + 39.9 * theta + 14.84 * w
    elif mode == 2:
        F = 2.45 * x + 4.89 * v + 51.45 * theta + 19.34 * w

    x, v, theta, w = rk4_step(x,v,theta,w,F,dt)

    draw_pendulum(x,theta,l)
    clock.tick(60)

pygame.quit()